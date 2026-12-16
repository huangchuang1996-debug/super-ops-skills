-- CinemaColorist: salva a arvore de nos do clipe atual como modelo (.drx) da skill.
-- Monte antes os 14 nos (rotulos "01 DENOISE" ... "14 CST SAIDA", ou so os nomes) no clipe selecionado.
-- ARQUIVO SO EM ASCII (o Fusion do Resolve no Windows nao le .lua com acento).
-- Log de diagnostico: <pasta de trabalho>\cinemacolorist_log.txt
local CFG = nil -- @@CFG@@ (o instalar-menu grava aqui a configuracao: o Resolve nao enxerga AppData\CinemaColorist)
local LOGF = (CFG and CFG.workdir or os.getenv("USERPROFILE")) .. "\\cinemacolorist_log.txt"
local function log(m)
  print("CinemaColorist: " .. tostring(m))
  local f = io.open(LOGF, "a")
  if f then f:write(os.date("%Y-%m-%d %H:%M:%S") .. " [0-modelo] " .. tostring(m) .. "\n") f:close() end
end

local function list_files(dir, pattern)
  local names = {}
  local p = io.popen('dir /b "' .. dir .. '\\' .. pattern .. '" 2>nul')
  if p then
    for line in p:lines() do if line ~= "" then names[#names + 1] = line end end
    p:close()
  end
  return names
end

local function main()
  log("iniciado")
  local resolve = resolve or Resolve()
  local cfg = CFG
  if type(cfg) ~= "table" then log("script sem configuracao: rode resolve_colorist.py instalar-menu") return end
  local proj = resolve:GetProjectManager():GetCurrentProject()
  local tl = proj and proj:GetCurrentTimeline()
  if not tl then log("abra um projeto com timeline") return end
  resolve:OpenPage("color")
  local item = tl:GetCurrentVideoItem()
  if not item then log("nenhum clipe selecionado na pagina Color") return end
  local g = item:GetNodeGraph()
  local n = g:GetNumNodes()
  local labs = {}
  for i = 1, n do labs[#labs + 1] = (g:GetNodeLabel(i) or "?") end
  log(n .. " nos -> " .. table.concat(labs, " | "))

  local gallery = proj:GetGallery()
  local album = gallery and gallery:GetCurrentStillAlbum()
  if not album then log("sem album de stills na Gallery") return end
  local still = tl:GrabStill()
  log("GrabStill -> " .. tostring(still))
  local stills = album:GetStills() or {}
  local last = nil
  for _, s in pairs(stills) do last = s end
  local nst = 0
  for _ in pairs(stills) do nst = nst + 1 end
  log("album atual com " .. nst .. " stills; ultimo=" .. tostring(last))

  local tpl = cfg.template
  local tpldir = tpl:match("^(.*)[\\/]")
  local work = cfg.workdir
  local tries = {
    { dir = work, fmt = "drx", s = still }, { dir = work .. "\\", fmt = "drx", s = still },
    { dir = work, fmt = "DRX", s = still }, { dir = work, fmt = "drx", s = last },
    { dir = tpldir, fmt = "drx", s = still },
  }
  local done = nil
  for i, t in ipairs(tries) do
    if t.s then
      local before = {}
      for _, nm in ipairs(list_files(t.dir:gsub("\\$", ""), "*.drx")) do before[nm] = true end
      local okx = album:ExportStills({ t.s }, t.dir, "cc_template", t.fmt)
      local new = nil
      for _, nm in ipairs(list_files(t.dir:gsub("\\$", ""), "*.drx")) do if not before[nm] then new = nm end end
      log(string.format("tentativa %d: ExportStills(dir=%s, fmt=%s) -> %s, arquivo novo=%s", i, t.dir, t.fmt, tostring(okx), tostring(new)))
      if new then done = t.dir:gsub("\\$", "") .. "\\" .. new break end
    end
  end
  if not done then
    -- diagnostico: o ExportStills funciona em algum formato?
    local okj = still and album:ExportStills({ still }, work, "cc_teste", "jpg")
    log("diagnostico: ExportStills em jpg -> " .. tostring(okj) .. "; jpgs na pasta: " .. table.concat(list_files(work, "cc_teste*"), ", "))
    log("FALHOU: exporte o still a mao (Gallery > clique direito no still > Export > formato .drx) para " .. work)
    return
  end
  os.remove(tpl)
  local okr, er = os.rename(done, tpl)
  if not okr then log("arquivo salvo em " .. done .. " (nao consegui mover para " .. tpl .. ": " .. tostring(er) .. ")") return end
  log("modelo salvo em " .. tpl)
end

local ok, err = xpcall(main, debug.traceback)
if not ok then log("ERRO: " .. tostring(err)) end
