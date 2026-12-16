-- CinemaColorist (Resolve gratuito ou Studio): aplica o modelo de nos (em versao local nova
-- "CinemaColorist", preservando a nota anterior), exporta 1 frame por plano e grava shots.json.
-- ARQUIVO SO EM ASCII (o Fusion do Resolve no Windows nao le .lua com acento).
-- Log de diagnostico: %APPDATA%\CinemaColorist\log.txt
local CFG = nil -- @@CFG@@ (o instalar-menu grava aqui a configuracao: o Resolve nao enxerga AppData\CinemaColorist)
local LOGF = (CFG and CFG.workdir or os.getenv("USERPROFILE")) .. "\\cinemacolorist_log.txt"
local function log(m)
  print("CinemaColorist: " .. tostring(m))
  local f = io.open(LOGF, "a")
  if f then f:write(os.date("%Y-%m-%d %H:%M:%S") .. " [1-exportar] " .. tostring(m) .. "\n") f:close() end
end
local function esc(s) s = tostring(s or "") return (s:gsub("\\", "\\\\"):gsub('"', '\\"')) end
local function wait(t) if bmd and bmd.wait then bmd.wait(t) end end
local function mkdir(p) if bmd and bmd.createdir then bmd.createdir(p) else os.execute('mkdir "' .. p .. '" 2>nul') end end
local function file_exists(p) local f = io.open(p, "rb") if f then f:close() return true end return false end

local function main()
  log("iniciado")
  local resolve = resolve or Resolve()
  local cfg = CFG
  if type(cfg) ~= "table" then log("script sem configuracao: rode resolve_colorist.py instalar-menu") return end
  local proj = resolve:GetProjectManager():GetCurrentProject()
  local tl = proj and proj:GetCurrentTimeline()
  if not tl then log("abra um projeto com timeline") return end
  resolve:OpenPage("color")

  local work = cfg.workdir
  mkdir(work) mkdir(work .. "\\frames")
  local fps = tonumber(tl:GetSetting("timelineFrameRate")) or 24
  local nfps = math.floor(fps + 0.5)
  local function tc(frame)
    local h = math.floor(frame / (3600 * nfps)); local r = frame - h * 3600 * nfps
    local m = math.floor(r / (60 * nfps)); r = r - m * 60 * nfps
    local s = math.floor(r / nfps); local f = r - s * nfps
    return string.format("%02d:%02d:%02d:%02d", h, m, s, f)
  end

  -- marcadores da timeline = inicio de cena
  local start = tl:GetStartFrame()
  local mk = tl:GetMarkers() or {}
  local keys, marks = {}, {}
  for k, v in pairs(mk) do if type(k) == "number" and type(v) == "table" then keys[#keys + 1] = k end end
  table.sort(keys)
  for _, k in ipairs(keys) do
    local info = mk[k]
    marks[#marks + 1] = { frame = start + math.floor(k), name = (info.name and info.name ~= "" and info.name) or ("Cena " .. (#marks + 1)) }
  end
  log("fps " .. fps .. ", inicio " .. start .. ", marcadores " .. #marks)

  local wanted = {}
  for t in tostring(cfg.tracks or ""):gmatch("%d+") do wanted[tonumber(t)] = true end
  local items = {}
  for t = 1, tl:GetTrackCount("video") do
    if next(wanted) == nil or wanted[t] then
      -- a lista que o Resolve devolve ao Lua traz campos numericos alem dos clipes: so objetos contam
      for _, it in pairs(tl:GetItemListInTrack("video", t) or {}) do
        if type(it) == "userdata" or type(it) == "table" then items[#items + 1] = { t = t, it = it } end
      end
    end
  end
  table.sort(items, function(a, b) if a.it:GetStart() == b.it:GetStart() then return a.t < b.t end return a.it:GetStart() < b.it:GetStart() end)
  log(#items .. " planos de video")

  local tpl = cfg.template
  local has_tpl = tpl and file_exists(tpl)
  if not has_tpl then log("AVISO: modelo de nos nao encontrado (" .. tostring(tpl) .. ") - frames saem sem o modelo") end
  local rows, names, nameidx = {}, {}, {}
  for i, e in ipairs(items) do
    local it = e.it
    local sid = string.format("P%03d", i)
    if has_tpl then
      local vn = it:GetVersionNameList(0) or {}
      local found = false
      for _, v in pairs(vn) do if v == "CinemaColorist" then found = true end end
      if not found then it:AddVersion("CinemaColorist", 0) end
      it:LoadVersionByName("CinemaColorist", 0)
      local okg = it:GetNodeGraph():ApplyGradeFromDRX(tpl, 0)
      if not okg then log(sid .. ": ApplyGradeFromDRX falhou") end
    end
    local mid = math.floor((it:GetStart() + it:GetEnd()) / 2)
    tl:SetCurrentTimecode(tc(mid))
    wait(0.35)
    local fpath = work .. "\\frames\\" .. sid .. ".png"
    local okf = proj:ExportCurrentFrameAsStill(fpath)
    local scene = nil
    for _, m in ipairs(marks) do if m.frame <= it:GetStart() + 1 then scene = m.name end end
    if scene and not nameidx[scene] then names[#names + 1] = scene nameidx[scene] = #names end
    rows[#rows + 1] = string.format('{"id":"%s","uid":"%s","name":"%s","index":%d,"track":%d,"start":%d,"end":%d,"frame":%s,"marker_scene":%s,"scene":%s}',
      sid, esc(it:GetUniqueId()), esc(it:GetName()), i, e.t, it:GetStart(), it:GetEnd(),
      okf and ('"frames/' .. sid .. '.png"') or "null",
      scene and ('"' .. esc(scene) .. '"') or "null",
      scene and ('"' .. nameidx[scene] .. '"') or "null")
    log(string.format("%s V%d %s [%d-%d] frame=%s", sid, e.t, tostring(it:GetName()), it:GetStart(), it:GetEnd(), okf and "ok" or "FALHOU"))
  end
  local nm = {}
  for _, n in ipairs(names) do nm[#nm + 1] = '"' .. esc(n) .. '"' end
  local fh = io.open(work .. "\\shots.json", "w")
  fh:write(string.format('{"source":"resolve","project":"%s","timeline":"%s","fps":%s,"template":%s,"scene_names":[%s],"shots":[\n%s\n]}\n',
    esc(proj:GetName()), esc(tl:GetName()), tostring(fps), has_tpl and ('"' .. esc(tpl) .. '"') or "null",
    table.concat(nm, ","), table.concat(rows, ",\n")))
  fh:close()
  log(#rows .. " planos exportados -> " .. work .. "\\shots.json")
end

local ok, err = xpcall(main, debug.traceback)
if not ok then log("ERRO: " .. tostring(err)) end
