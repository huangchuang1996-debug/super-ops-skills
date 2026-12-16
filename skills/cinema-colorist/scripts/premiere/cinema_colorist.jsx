/*  CinemaColorist \u2014 Premiere Pro (ExtendScript, BETA)
    Chamado pelo painel CEP (Janela > Extens\u00f5es > CinemaColorist) ou pelo VS Code (ExtendScript Debugger).
      ccExport(workdir)   -> workdir/shots.json   (planos da sequ\u00eancia ativa: m\u00eddia, in/out, tempo na timeline)
      ccApply(workdir)    -> l\u00ea workdir/plano/plan.json:
                             * Lumetri no CLIPE com a corre\u00e7\u00e3o prim\u00e1ria do plano (Exposure/Contrast/Temperature/Tint)
                             * por cena, camadas de ajuste nomeadas por fun\u00e7\u00e3o (AL_01..AL_06) a partir do item
                               de projeto "CC_AJUSTE" (crie 1 Camada de Ajuste no projeto e renomeie assim)
                             * contraste e satura\u00e7\u00e3o viram sliders; LUTs (SMH/HSL/LOOK) ficam indicados no nome da camada
      ccDiagnose(workdir) -> workdir/lumetri_props.json (nomes reais dos par\u00e2metros do Lumetri neste Premiere/idioma)
*/

function ccLog(arr, s) { arr.push(s); }

function ccRead(path) {
    var f = new File(path); f.encoding = "UTF-8";
    if (!f.open("r")) return null;
    var t = f.read(); f.close(); return t;
}
function ccWrite(path, text) {
    var f = new File(path); f.encoding = "UTF-8";
    if (!f.parent.exists) f.parent.create();
    f.open("w"); f.write(text); f.close();
}
function ccQ(s) {
    s = String(s);
    return '"' + s.replace(/\\/g, "\\\\").replace(/"/g, '\\"').replace(/\n/g, "\\n").replace(/\r/g, "") + '"';
}
function ccToJSON(v) {
    if (v === null || v === undefined) return "null";
    if (typeof v === "number" || typeof v === "boolean") return String(v);
    if (typeof v === "string") return ccQ(v);
    if (v instanceof Array) {
        var a = []; for (var i = 0; i < v.length; i++) a.push(ccToJSON(v[i])); return "[" + a.join(",") + "]";
    }
    var o = []; for (var k in v) { if (v.hasOwnProperty(k)) o.push(ccQ(k) + ":" + ccToJSON(v[k])); }
    return "{" + o.join(",") + "}";
}
function ccPad(n) { var s = String(n); while (s.length < 3) s = "0" + s; return s; }
function ccIsAdjustment(item) {
    try { if (item.projectItem && item.projectItem.isAdjustmentLayer && item.projectItem.isAdjustmentLayer()) return true; } catch (e) {}
    try { var p = item.projectItem.getMediaPath(); if (!p) return true; } catch (e2) { return true; }
    return false;
}

function ccExport(workdir) {
    var seq = app.project.activeSequence;
    if (!seq) return "ERRO: nenhuma sequ\u00eancia ativa";
    var shots = [], all = [];
    for (var t = 0; t < seq.videoTracks.numTracks; t++) {
        var tr = seq.videoTracks[t];
        for (var c = 0; c < tr.clips.numItems; c++) {
            var it = tr.clips[c];
            if (ccIsAdjustment(it)) continue;
            all.push({ t: t, c: c, it: it });
        }
    }
    all.sort(function (a, b) { return a.it.start.seconds - b.it.start.seconds || a.t - b.t; });
    for (var i = 0; i < all.length; i++) {
        var e = all[i], it = e.it;
        var inS = it.inPoint.seconds, outS = it.outPoint.seconds;
        shots.push({ id: "P" + ccPad(i + 1), uid: it.nodeId, name: it.name, index: i + 1, track: e.t + 1,
            start: it.start.seconds, end: it.end.seconds, media: it.projectItem.getMediaPath(),
            source_seconds: (inS + outS) / 2, frame: null, scene: null });
    }
    var doc = { source: "premiere", project: app.project.name, timeline: seq.name, fps: 1 / seq.getSettings().videoFrameRate.seconds, shots: shots };
    ccWrite(workdir + "/shots.json", ccToJSON(doc));
    return "OK: " + shots.length + " planos -> " + workdir + "/shots.json";
}

var CC_ALIASES = {
    "Exposure": ["Exposure", "Exposi\u00e7\u00e3o", "Exposicao"],
    "Contrast": ["Contrast", "Contraste"],
    "Temperature": ["Temperature", "Temperatura"],
    "Tint": ["Tint", "Matiz", "Tonalidade"],
    "Saturation": ["Saturation", "Satura\u00e7\u00e3o", "Saturacao"],
    "Amount": ["Amount", "Quantidade"]
};

function ccLumetri(clip) {
    for (var i = 0; i < clip.components.numItems; i++) {
        var dn = clip.components[i].displayName;
        if (dn === "Lumetri Color" || dn === "Cor Lumetri" || dn === "Cor de Lumetri" || dn === "Lumetri") return clip.components[i];
    }
    return null;
}

var CC_SELF = $.fileName;  // caminho deste .jsx (para a acao "recarregar")

function ccReload(workdir) {
    // $.fileName nao aponta para o arquivo instalado no CEP: usa o caminho real da extensao
    var cands = [Folder.userData.fsName + "/Adobe/CEP/extensions/CinemaColorist/cinema_colorist.jsx", CC_SELF];
    for (var i = 0; i < cands.length; i++) {
        var f = new File(cands[i]);
        if (f.exists) { $.evalFile(f); return "OK: script recarregado de " + f.fsName; }
    }
    return "ERRO: nao achei o script instalado (" + cands.join(" ; ") + ")";
}

// item QE equivalente ao clipe: os itens QE de uma trilha seguem a ordem dos clipes, com "Empty" nos buracos
function ccQeItem(trackIdx, clip, log) {
    app.enableQE();
    var qt = qe.project.getActiveSequence().getVideoTrackAt(trackIdx);
    var tr = app.project.activeSequence.videoTracks[trackIdx];
    var ordem = -1;
    for (var c = 0; c < tr.clips.numItems; c++) { if (tr.clips[c].nodeId === clip.nodeId) ordem = c; }
    var k = -1;
    for (var i = 0; i < qt.numItems; i++) {
        var q = qt.getItemAt(i);
        if (!q || q.type === "Empty") continue;
        k++;
        if (k === ordem) {
            if (log) ccLog(log, "  QE item " + i + " (" + q.name + ") para clipe " + ordem + " (" + clip.name + ")");
            return q;
        }
    }
    if (log) ccLog(log, "  QE: item nao encontrado (ordem " + ordem + ", itens QE " + qt.numItems + ")");
    return null;
}

function ccFreshClip(trackIdx, nodeId) {
    var tr = app.project.activeSequence.videoTracks[trackIdx];
    for (var i = 0; i < tr.clips.numItems; i++) { if (tr.clips[i].nodeId === nodeId) return tr.clips[i]; }
    return null;
}

function ccLumetriFx(log) {
    app.enableQE();
    var names = ["Lumetri Color", "Cor Lumetri", "Lumetri"];
    for (var k = 0; k < names.length; k++) {
        var fx = null;
        try { fx = qe.project.getVideoEffectByName(names[k]); } catch (e) {}
        if (fx) { if (log) ccLog(log, "  efeito QE: '" + names[k] + "'"); return fx; }
    }
    if (log) ccLog(log, "  QE: efeito Lumetri nao encontrado por nenhum nome");
    return null;
}

function ccAddLumetri(trackIdx, clip, log) {
    var q = ccQeItem(trackIdx, clip, log);
    var fx = ccLumetriFx(log);
    if (!q || !fx) return null;
    var antes = ccFreshClip(trackIdx, clip.nodeId).components.numItems;
    var r = null;
    try { r = q.addVideoEffect(fx); } catch (e) { ccLog(log, "  addVideoEffect erro: " + e); }
    var fresh = ccFreshClip(trackIdx, clip.nodeId);
    ccLog(log, "  addVideoEffect -> " + r + "; componentes " + antes + " -> " + fresh.components.numItems);
    return fresh;
}

function ccEnsureLumetri(trackIdx, clip, log) {
    var l = ccLumetri(clip);
    if (l) return l;
    var fresh = ccAddLumetri(trackIdx, clip, log);
    return fresh ? ccLumetri(fresh) : null;
}

function ccEstudo(workdir) {
    // adiciona 1 Lumetri em cada clipe da V1, poe Exposure=0.5 no primeiro, salva e devolve o diagnostico
    var log = [], seq = app.project.activeSequence, tr = seq.videoTracks[0];
    for (var i = 0; i < tr.clips.numItems; i++) {
        var clip = tr.clips[i];
        var lum = ccEnsureLumetri(0, clip, log);
        ccLog(log, clip.name + ": lumetri=" + (lum ? lum.displayName : "nenhum"));
        if (lum && i === 0) {
            for (var p = 0; p < lum.properties.numItems; p++) {
                var pr = lum.properties[p], v = null;
                try { v = pr.getValue(); } catch (e) { v = "?"; }
                ccLog(log, "    [" + p + "] " + pr.displayName + " = " + String(v).substr(0, 60));
            }
            ccSet(lum, "Exposure", 0.5, log);
        }
    }
    ccLog(log, ccSave(workdir));
    ccWrite(workdir + "/estudo_log.txt", log.join("\n"));
    return "OK: estudo -> " + workdir + "/estudo_log.txt";
}

function ccSet(comp, key, value, log) {
    var names = CC_ALIASES[key] || [key];
    for (var i = 0; i < comp.properties.numItems; i++) {
        var p = comp.properties[i];
        for (var n = 0; n < names.length; n++) {
            if (p.displayName === names[n]) {
                try { p.setValue(value, true); return true; } catch (e) { ccLog(log, "  falha " + key + ": " + e); return false; }
            }
        }
    }
    ccLog(log, "  par\u00e2metro n\u00e3o encontrado: " + key + " (rode Diagn\u00f3stico)");
    return false;
}

function ccFindProjectItem(root, name) {
    for (var i = 0; i < root.children.numItems; i++) {
        var c = root.children[i];
        if (c.name === name) return c;
        if (c.type === 2) { var r = ccFindProjectItem(c, name); if (r) return r; }
    }
    return null;
}

function ccApply(workdir) {
    var log = [];
    var txt = ccRead(workdir + "/plano/plan.json");
    if (!txt) return "ERRO: plano n\u00e3o encontrado em " + workdir + "/plano/plan.json";
    var plan = eval("(" + txt + ")");
    var seq = app.project.activeSequence;
    if (!seq) return "ERRO: nenhuma sequ\u00eancia ativa";
    var byId = {}, maxTrack = 0;
    for (var t = 0; t < seq.videoTracks.numTracks; t++) {
        var tr = seq.videoTracks[t];
        for (var c = 0; c < tr.clips.numItems; c++) {
            var it = tr.clips[c];
            if (ccIsAdjustment(it)) continue;
            byId[it.nodeId] = { t: t, it: it };
            if (t + 1 > maxTrack) maxTrack = t + 1;
        }
    }
    // 1) prim\u00e1ria por plano (no pr\u00f3prio clipe)
    var ok = 0;
    for (var i = 0; i < plan.shots.length; i++) {
        var sh = plan.shots[i], e = byId[sh.uid];
        if (!e) { ccLog(log, sh.id + ": clipe n\u00e3o encontrado"); continue; }
        var lum = ccEnsureLumetri(e.t, e.it, log);
        if (!lum) continue;
        var v = sh.premiere.clip_lumetri_basico;
        ccSet(lum, "Temperature", v.Temperature, log);
        ccSet(lum, "Tint", v.Tint, log);
        ccSet(lum, "Exposure", v.Exposure, log);
        ccSet(lum, "Contrast", v.Contrast, log);
        ok++;
        ccLog(log, sh.id + " " + sh.nome + ": prim\u00e1ria aplicada");
    }
    // 2) camadas de ajuste por cena
    var al = ccFindProjectItem(app.project.rootItem, "CC_AJUSTE");
    var layers = ["AL_01_CONTRASTE", "AL_02_SMH (LUT " + "SMH)", "AL_03_SATURACAO", "AL_04_HSL (LUT HSL)", "AL_05_LOOK (LUT CURVA)", "AL_06_POLISH"];
    var lutHint = [];
    if (!al) {
        ccLog(log, "Camadas de ajuste: crie uma Camada de Ajuste no painel Projeto, renomeie para CC_AJUSTE e rode de novo.");
    } else {
        var need = maxTrack + layers.length;
        if (seq.videoTracks.numTracks < need) {
            try { app.enableQE(); qe.project.getActiveSequence().addTracks(need - seq.videoTracks.numTracks, seq.videoTracks.numTracks, 0); }
            catch (e3) { ccLog(log, "n\u00e3o consegui criar trilhas: " + e3); }
        }
        for (var s = 0; s < plan.scenes.length; s++) {
            var sc = plan.scenes[s], st = 1e9, en = 0;
            for (var k = 0; k < sc.shots.length; k++) {
                for (var j = 0; j < plan.shots.length; j++) {
                    if (plan.shots[j].id === sc.shots[k] && byId[plan.shots[j].uid]) {
                        var cl = byId[plan.shots[j].uid].it;
                        if (cl.start.seconds < st) st = cl.start.seconds;
                        if (cl.end.seconds > en) en = cl.end.seconds;
                    }
                }
            }
            if (en <= st) continue;
            for (var L = 0; L < layers.length; L++) {
                var trk = seq.videoTracks[maxTrack + L];
                if (!trk) continue;
                trk.overwriteClip(al, st);
                var placed = null;
                for (var q2 = 0; q2 < trk.clips.numItems; q2++) {
                    if (Math.abs(trk.clips[q2].start.seconds - st) < 0.02) placed = trk.clips[q2];
                }
                if (!placed) { ccLog(log, "  n\u00e3o posicionou " + layers[L]); continue; }
                var endT = new Time(); endT.seconds = en; placed.end = endT;
                try { placed.name = "C" + sc.id + " " + layers[L]; } catch (e4) {}
                var lum2 = ccEnsureLumetri(maxTrack + L, placed, log);
                if (lum2) {
                    if (L === 0) ccSet(lum2, "Contrast", sc.premiere_contrast, log);
                    if (L === 2) ccSet(lum2, "Saturation", sc.premiere_saturation, log);
                }
            }
            lutHint.push("Cena " + sc.id + ": AL_02 <- " + sc.luts.SMH + " | AL_04 <- " + sc.luts.HSL + " | AL_05 (Criativo > Look) <- " + sc.luts.CURVA);
        }
    }
    ccWrite(workdir + "/plano/premiere_log.txt", log.join("\n") + "\n\nLUTs para carregar (Lumetri > Corre\u00e7\u00e3o b\u00e1sica > LUT de entrada / Criativo > Look):\n" + lutHint.join("\n"));
    return "OK: " + ok + "/" + plan.shots.length + " planos. Detalhes: " + workdir + "/plano/premiere_log.txt";
}

function ccDiagnose(workdir) {
    var seq = app.project.activeSequence;
    var sel = seq.getSelection();
    if (!sel || !sel.length) return "Selecione um clipe com Lumetri aplicado";
    var out = [];
    var comp = ccLumetri(sel[0]);
    if (!comp) return "O clipe selecionado n\u00e3o tem Lumetri";
    for (var i = 0; i < comp.properties.numItems; i++) {
        var p = comp.properties[i], val = null;
        try { val = p.getValue(); } catch (e) {}
        out.push({ index: i, name: p.displayName, value: (typeof val === "number") ? val : String(val).substr(0, 40) });
    }
    ccWrite(workdir + "/lumetri_props.json", ccToJSON({ component: comp.displayName, props: out }));
    return "OK: " + out.length + " par\u00e2metros -> " + workdir + "/lumetri_props.json";
}

function ccSave(workdir) {
    var p = app.project.path;
    var f = p ? new File(p) : null;
    if (!f || !f.exists) {  // projeto nunca salvo ("Untitled"): salva na pasta de trabalho, sem janela
        var alvo = workdir + "/teste_premiere.prproj";
        app.project.saveAs(alvo);
        return "OK: projeto salvo como " + app.project.path;
    }
    app.project.save();
    return "OK: projeto salvo em " + app.project.path;
}

function ccInfo(workdir) {
    var seq = app.project.activeSequence;
    return ccToJSON({ project: app.project.name, path: app.project.path, sequence: seq ? seq.name : null,
                      sequenceId: seq ? seq.sequenceID : null });
}

function ccReopen(workdir) {
    // reabre o projeto salvo em disco (depois que a skill gravou os LUTs no .prproj)
    var p = app.project.path;
    app.project.closeDocument(0, 0);  // fecha sem salvar por cima do que a skill gravou
    var ok = app.openDocument(p, true, true, true, true);
    return "OK: reaberto=" + ok + " " + p;
}

/* MODO AUTOMATICO: o painel chama ccPoll a cada 1,5 s. Se existir <workdir>/_cc_cmd.txt com o NOME de
   uma acao da lista abaixo, executa essa acao, apaga o pedido e grava o resultado em <workdir>/_cc_out.txt.
   Nao executa codigo arbitrario: so as acoes desta lista fechada. */
function ccAbrirCor(workdir) {
    // abre a copia colorida gerada pela skill (<workdir>/teste_premiere_cor.prproj) e a sequencia dela
    var alvo = new File(workdir + "/teste_premiere_cor.prproj");
    if (!alvo.exists) return "ERRO: nao existe " + alvo.fsName;
    var ok = app.openDocument(alvo.fsName, true, true, true, true);
    var proj = null;
    for (var i = 0; i < app.projects.numProjects; i++) {
        if (app.projects[i].path.toLowerCase() === alvo.fsName.toLowerCase()) proj = app.projects[i];
    }
    if (!proj) return "aberto=" + ok + " mas o projeto nao apareceu na lista";
    var seqs = proj.sequences.numSequences;
    if (seqs > 0) proj.openSequence(proj.sequences[0].sequenceID);
    return "OK: aberto=" + ok + " projeto=" + proj.name + " sequencias=" + seqs;
}

function ccVerificar(workdir) {
    var seq = app.project.activeSequence;
    if (!seq) return "ERRO: sem sequencia ativa";
    var out = [];
    var tr = seq.videoTracks[0];
    for (var i = 0; i < tr.clips.numItems; i++) {
        var c = tr.clips[i], nomes = [];
        for (var k = 0; k < c.components.numItems; k++) {
            var comp = c.components[k], extra = "";
            if (comp.displayName.indexOf("Lumetri") >= 0) {
                for (var p = 0; p < comp.properties.numItems; p++) {
                    if (comp.properties[p].displayName === "Input LUT") {
                        try { extra = "(InputLUT=" + comp.properties[p].getValue() + ")"; } catch (e) {}
                    }
                }
            }
            nomes.push(comp.displayName + extra);
        }
        out.push(c.name + ": " + nomes.join(" | "));
    }
    var txt = "projeto " + app.project.name + " / sequencia " + seq.name + "\n" + out.join("\n");
    ccWrite(workdir + "/verificar_log.txt", txt);
    return txt.substr(0, 1500);
}

var CC_ACOES = { exportar: ccExport, aplicar: ccApply, diagnostico: ccDiagnose, salvar: ccSave,
                 info: ccInfo, reabrir: ccReopen, recarregar: ccReload, estudo: ccEstudo,
                 abrir_cor: ccAbrirCor, verificar: ccVerificar };

function ccPoll(workdir) {
    var f = new File(workdir + "/_cc_cmd.txt");
    if (!f.exists) return "idle";
    f.open("r"); var nome = f.read().replace(/\s+/g, ""); f.close();
    try { f.remove(); } catch (e0) {}
    var fn = CC_ACOES[nome], res;
    if (!fn) {
        res = "ERRO: acao desconhecida '" + nome + "'";
    } else {
        try { res = fn(workdir); } catch (e) { res = "ERRO em " + nome + ": " + e + " (linha " + e.line + ")"; }
    }
    ccWrite(workdir + "/_cc_out.txt", String(res));
    return nome + ": " + String(res).substr(0, 200);
}
