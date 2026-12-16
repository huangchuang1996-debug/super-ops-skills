-- CinemaColorist (Resolve gratuito ou Studio): le <workdir>\plano\plan.lua e grava, plano a plano,
-- os valores CDL em cada no rotulado (03..09), os LUTs dos nos 11/12, grupos de cor por cena e cor de clipe.
-- ARQUIVO SO EM ASCII (o Fusion do Resolve no Windows nao le .lua com acento).
-- Log de diagnostico: %APPDATA%\CinemaColorist\log.txt
local CFG = nil -- @@CFG@@ (o instalar-menu grava aqui a configuracao: o Resolve nao enxerga AppData\CinemaColorist)
local LOGF = (CFG and CFG.workdir or os.getenv("USERPROFILE")) .. "\\cinemacolorist_log.txt"
local function log(m)
  print("CinemaColorist: " .. tostring(m))
  local f = io.open(LOGF, "a")
  if f then f:write(os.date("%Y-%m-%d %H:%M:%S") .. " [2-aplicar] " .. tostring(m) .. "\n") f:close() end
end
local function file_exists(p) local f = io.open(p, "rb") if f then f:close() return true end return false end
local function copy(src, dst)
  local a = io.open(src, "rb") if not a then return false end
  local data = a:read("*a") a:close()
  local b = io.open(dst, "wb") if not b then return false end
  b:write(data) b:close() return true
end
-- reconhece o no pelo numero ("05 CONTRASTE"), pelo nome ("CONTRASTE") ou, com 14 nos, pela posicao
local function label_key(lab)
  local u = string.upper(lab or "")
  local num = u:match("^%s*(%d%d?)")
  if num then return string.format("%02d", tonumber(num)) end
  if u:find("CST") then
    if u:find("ENTR") or u:find("IN") then return "02" end
    if u:find("SA") or u:find("OUT") then return "14" end
  end
  local names = { { "DENOIS", "01" }, { "RUIDO", "01" }, { "EXPOS", "03" }, { "BALAN", "04" }, { "WB", "04" },
    { "CONTRAST", "05" }, { "SOMBRA", "06" }, { "MEIO", "07" }, { "ALTA", "08" }, { "SATURA", "09" },
    { "PELE", "10" }, { "SKIN", "10" }, { "HSL", "11" }, { "LOOK", "12" }, { "LUT", "12" }, { "POLISH", "13" } }
  for _, p in ipairs(names) do if u:find(p[1], 1, true) then return p[2] end end
  return nil
end
local function node_map(g)
  local map, count = {}, 0
  local n = g:GetNumNodes()
  for i = 1, n do
    local k = label_key(g:GetNodeLabel(i))
    if k and not map[k] then map[k] = i count = count + 1 end
  end
  if count < 10 and n == 14 then -- sem rotulos reconheciveis: usa a ordem do modelo
    map, count = {}, 14
    for i = 1, 14 do map[string.format("%02d", i)] = i end
  end
  return map, count
end

local function main()
  log("iniciado")
  local resolve = resolve or Resolve()
  local cfg = CFG
  if type(cfg) ~= "table" then log("script sem configuracao: rode resolve_colorist.py instalar-menu") return end
  local planpath = cfg.workdir .. "\\plano\\plan.lua"
  local okp, plan = pcall(dofile, planpath)
  if not okp or type(plan) ~= "table" then log("plano nao lido (" .. planpath .. "): " .. tostring(plan)) return end
  local proj = resolve:GetProjectManager():GetCurrentProject()
  local tl = proj and proj:GetCurrentTimeline()
  if not tl then log("abra um projeto com timeline") return end
  resolve:OpenPage("color")

  -- instala LUTs na pasta de LUTs do Resolve
  local safe = tostring(plan.projeto or "projeto"):gsub("[^%w%- ]", "_"):sub(1, 40)
  local lutdir = cfg.lutroot .. "\\CinemaColorist\\" .. safe
  if bmd and bmd.createdir then bmd.createdir(cfg.lutroot .. "\\CinemaColorist") bmd.createdir(lutdir)
  else os.execute('mkdir "' .. lutdir .. '" 2>nul') end
  local lutmap, ncopy = {}, 0
  for _, sh in ipairs(plan.shots) do
    for _, p in pairs(sh.luts) do
      if not lutmap[p] then
        local name = p:match("([^\\/]+)$")
        local dst = lutdir .. "\\" .. name
        if copy(p, dst) then lutmap[p] = dst ncopy = ncopy + 1 else lutmap[p] = p log("nao copiou LUT " .. p) end
      end
    end
  end
  proj:RefreshLUTList()
  log(ncopy .. " LUTs copiados para " .. lutdir)

  local byuid = {}
  for t = 1, tl:GetTrackCount("video") do
    for _, it in pairs(tl:GetItemListInTrack("video", t) or {}) do
      if type(it) == "userdata" or type(it) == "table" then byuid[it:GetUniqueId()] = it end
    end
  end
  local scenes = {}
  for _, sc in ipairs(plan.scenes) do scenes[sc.id] = sc end
  local groups = {}
  for _, g in pairs(proj:GetColorGroupsList() or {}) do
    if type(g) == "userdata" or type(g) == "table" then groups[g:GetName()] = g end
  end

  local okc, total = 0, 0
  for _, sh in ipairs(plan.shots) do
    total = total + 1
    local it = byuid[sh.uid]
    if not it then
      log(sh.id .. " nao encontrado na timeline (uid " .. tostring(sh.uid) .. ")")
    else
      -- versao nomeada (ex.: "CinemaColorist 2"): cria/carrega, sem apagar as versoes anteriores
      local vname = (plan.versao and plan.versao ~= "") and plan.versao or nil
      if vname then
        local found = false
        for _, v in pairs(it:GetVersionNameList(0) or {}) do if v == vname then found = true end end
        if not found then it:AddVersion(vname, 0) end
        it:LoadVersionByName(vname, 0)
      end
      local g = it:GetNodeGraph()
      local map, count = node_map(g)
      if count < 10 and cfg.template and file_exists(cfg.template) then
        if not vname then it:AddVersion("CinemaColorist", 0) it:LoadVersionByName("CinemaColorist", 0) end
        g = it:GetNodeGraph()
        g:ApplyGradeFromDRX(cfg.template, 0)
        g = it:GetNodeGraph()
        map, count = node_map(g)
      end
      local fails = {}
      for key, c in pairs(sh.nodes) do
        local idx = map[key]
        if not idx or not it:SetCDL({ NodeIndex = tostring(idx), Slope = c.Slope, Offset = c.Offset, Power = c.Power, Saturation = c.Saturation }) then
          fails[#fails + 1] = key .. (idx and ":cdl" or ":sem-no")
        end
      end
      for key, p in pairs(sh.luts) do
        local idx = map[key]
        local lp = lutmap[p] or p
        local rel = lp:sub(#cfg.lutroot + 2)
        if not idx then fails[#fails + 1] = key .. ":sem-no"
        elseif not (g:SetLUT(idx, lp) or g:SetLUT(idx, rel)) then fails[#fails + 1] = key .. ":lut" end
      end
      local sc = scenes[sh.cena]
      if sc then
        local gname = string.format("CENA %s - %s", tonumber(sc.id) and string.format("%02d", tonumber(sc.id)) or sc.id, sc.nome)
        if not groups[gname] then groups[gname] = proj:AddColorGroup(gname) end
        if groups[gname] then it:AssignToColorGroup(groups[gname]) end
        it:SetClipColor(sc.cor or "Orange")
      end
      if #fails == 0 then okc = okc + 1 end
      log(sh.id .. " (" .. count .. " nos rotulados) " .. (#fails == 0 and "OK" or ("falhas: " .. table.concat(fails, ","))))
    end
  end
  log(string.format("%d/%d planos aplicados. LUTs em %s", okc, total, lutdir))
end

local ok, err = xpcall(main, debug.traceback)
if not ok then log("ERRO: " .. tostring(err)) end
