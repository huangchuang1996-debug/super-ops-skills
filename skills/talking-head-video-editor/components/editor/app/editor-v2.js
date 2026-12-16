/* Sentence editor. Transcript grouping is metadata; audio decisions remain separate. */
let expandedSegments = new Set();
let segmentSelections = new Map();
let segmentPlaybackEnd = null;
let segmentPlaybackFrame = null;
let activeSentencePlayback = null;
let segmentSerial = 0;
let typingSnapshots = new Set();
let editSerial = 0;
let pendingSave = null;
let characterUnits = [];
let selectedCharacters = [];
let selectedCharAnchor = null;
let suppressCharacterClick = false;
let characterDrag = null;
let segmentHoverTimes = new Map();
let smoothPlayheadFrame = null;
let followedSegmentId = null;
let reviewMarks = new Set();
let reviewMarkRevision = 0;
let reviewMarkDirty = false;
let reviewMarkSerial = 0;
let reviewMarkPending = null;
let reviewMarkTimer = null;
let reviewMarkCursorId = null;

function scheduleSave() {
  clearTimeout(saveTimer);
  editSerial += 1;
  dirty = true;
  previewUrl = null; previewRevision = null;
  if (mode === 'edited') setMode('source');
  $('saveStatus').textContent = '保存中…';
  $('playNote').textContent = '剪辑已改动。点“剪辑后视频”生成当前决定的真实预览。';
  saveTimer = setTimeout(() => save(), 650);
}

async function save() {
  clearTimeout(saveTimer);
  while (dirty) {
    if (pendingSave) {
      const completed = await pendingSave;
      if (!completed) return false;
      continue;
    }
    const serial = editSerial;
    const body = JSON.stringify(project);
    pendingSave = (async () => {
      try {
        const response = await fetch('/api/project', {method: 'POST', headers: {'Content-Type': 'application/json'}, body});
        const result = await response.json();
        if (!response.ok) throw Error(result.error || `HTTP ${response.status}`);
        project.revision = result.revision;
        dirty = serial !== editSerial;
        $('saveStatus').textContent = dirty ? '保存中…' : `已保存 · 第 ${project.revision} 版`;
        return true;
      } catch (error) {
        $('saveStatus').textContent = '保存失败 · 请刷新核对';
        toast(`保存失败：${error.message}`);
        return false;
      }
    })();
    const completed = await pendingSave;
    pendingSave = null;
    if (!completed) return false;
  }
  return true;
}

function scheduleReviewMarkSave() {
  clearTimeout(reviewMarkTimer);
  reviewMarkSerial += 1;
  reviewMarkDirty = true;
  $('markStatus').textContent = '标注保存中…';
  reviewMarkTimer = setTimeout(saveReviewMarks, 350);
}

async function saveReviewMarks() {
  clearTimeout(reviewMarkTimer);
  while (reviewMarkDirty) {
    if (reviewMarkPending) {
      if (!(await reviewMarkPending)) return false;
      continue;
    }
    const serial = reviewMarkSerial;
    const body = JSON.stringify({revision: reviewMarkRevision, ids: [...reviewMarks]});
    reviewMarkPending = (async () => {
      try {
        const response = await fetch('/api/review-marks', {method: 'POST', headers: {'Content-Type': 'application/json'}, body});
        const result = await response.json();
        if (!response.ok) throw Error(result.error || `HTTP ${response.status}`);
        reviewMarkRevision = result.revision;
        reviewMarkDirty = serial !== reviewMarkSerial;
        $('markStatus').textContent = reviewMarkDirty ? '标注保存中…' : '标注已保存';
        return true;
      } catch (error) {
        $('markStatus').textContent = '标注保存失败';
        toast(`标注保存失败：${error.message}`);
        return false;
      }
    })();
    const completed = await reviewMarkPending;
    reviewMarkPending = null;
    if (!completed) return false;
  }
  return true;
}

function updateReviewMarkControls() {
  const count = project.segments.filter(segment => reviewMarks.has(segment.id)).length;
  $('markedOnlyBtn').textContent = `已标注 ${count}`;
  for (const id of ['prevMarkBtn', 'nextMarkBtn']) $(id).disabled = count === 0;
  for (const [id, value] of [['allBtn', 'all'], ['cutOnlyBtn', 'cut'], ['keptOnlyBtn', 'kept'], ['markedOnlyBtn', 'marked']]) {
    const active = filter === value;
    $(id).classList.toggle('filter-selected', active);
    $(id).setAttribute('aria-pressed', String(active));
  }
}

function toggleReviewMark(index) {
  const segment = project.segments[index];
  if (!segment) return;
  if (reviewMarks.has(segment.id)) {
    reviewMarks.delete(segment.id);
    if (reviewMarkCursorId === segment.id) reviewMarkCursorId = null;
  } else {
    reviewMarks.add(segment.id);
    reviewMarkCursorId = segment.id;
  }
  renderTranscript();
  scheduleReviewMarkSave();
}

function navigateReviewMark(direction) {
  const indices = project.segments.map((segment, index) => reviewMarks.has(segment.id) ? index : -1).filter(index => index >= 0);
  if (!indices.length) {toast('还没有标注句段'); return;}
  let current = project.segments.findIndex(segment => segment.id === reviewMarkCursorId);
  if (current < 0) current = project.segments.findIndex(segment => segment.start <= currentSourceTime() && currentSourceTime() < segment.end);
  const target = direction > 0
    ? (indices.find(index => index > current) ?? indices[0])
    : ([...indices].reverse().find(index => index < current) ?? indices.at(-1));
  const segment = project.segments[target];
  reviewMarkCursorId = segment.id;
  // Show neighboring sentences around the marked point while reviewing it.
  filter = 'all';
  renderTranscript();
  document.querySelector(`[data-segment-id="${segment.id}"]`)?.scrollIntoView({block: 'center'});
  setWaveCenter(segment.start);
  if (mode === 'edited' && segmentStatus(segment) === 'deleted') setMode('source');
  jumpToSentence(target);
}

function segmentId() {
  segmentSerial += 1;
  return `sentence-${Date.now()}-${segmentSerial}`;
}

function sourceText(segment) {
  return project.transcript.slice(segment.first, segment.last + 1).map(token => token.text).join('');
}

function segmentText(segment) {
  return segment.text === undefined ? sourceText(segment) : segment.text;
}

function playbackSegment(time) {
  const exact = project.segments.find(row => row.start <= time && time < row.end);
  if (exact) return {row: exact, exact: true};
  const nearby = project.segments.reduce((best, row) => {
    const distance = Math.min(Math.abs(time - row.start), Math.abs(time - row.end));
    return !best || distance < best.distance ? {row, distance} : best;
  }, null);
  return {row: nearby?.row || null, exact: false};
}

function scrollToSegment(row) {
  const box = $('transcript');
  const card = [...box.querySelectorAll('.segment-card')].find(node => node.dataset.segmentId === row.id);
  if (!card) return false;
  const boxRect = box.getBoundingClientRect(), cardRect = card.getBoundingClientRect();
  box.scrollTo({top: box.scrollTop + cardRect.top - boxRect.top - Math.min(80, box.clientHeight * 0.2), behavior: 'smooth'});
  return true;
}

function updatePlaybackLocator() {
  if (!project) return;
  const time = currentSourceTime();
  const {row, exact} = playbackSegment(time);
  $('playbackPosition').textContent = mode === 'edited'
    ? `播放位置：成片 ${fmt(video.currentTime)} · 原片 ${fmt(time)}`
    : `播放位置：原片 ${fmt(time)}`;
  $('jumpToCurrent').disabled = !row;
  if (!row) {$('playbackSentence').textContent = '当前没有识别句段'; return;}
  const index = project.segments.indexOf(row) + 1;
  const excerpt = segmentText(row).replace(/\s+/g, ' ').slice(0, 27);
  const hidden = !document.querySelector(`[data-segment-id="${row.id}"]`);
  $('playbackSentence').textContent = `${exact ? '' : '停顿附近 · '}第 ${index}/${project.segments.length} 段：${excerpt}${hidden ? '（当前筛选未显示）' : ''}`;
}

function autoSegments() {
  const rows = [];
  let first = 0, chars = 0;
  for (let i = 0; i < project.transcript.length; i++) {
    const token = project.transcript[i];
    const next = project.transcript[i + 1];
    chars += token.text.length;
    const seconds = token.end - project.transcript[first].start;
    const gap = next ? next.start - token.end : Infinity;
    const strong = /[。！？!?；;]$/.test(token.text);
    const comma = /[，,、：:]$/.test(token.text);
    const end = !next || (strong && chars >= 3) ||
      (comma && seconds >= 2.3 && chars >= 8) ||
      (gap >= 0.65 && seconds >= 1.2) ||
      (seconds >= 8.5 && (comma || gap >= 0.22)) || seconds >= 11;
    if (!end) continue;
    const previousEnd = rows.length ? rows[rows.length - 1].end : 0;
    const start = Math.max(previousEnd, project.transcript[first].start);
    const finish = Math.max(start + 0.03, token.end);
    rows.push({id: segmentId(), first, last: i, start: +start.toFixed(3),
      end: +Math.min(project.source_duration, finish).toFixed(3)});
    first = i + 1;
    chars = 0;
  }
  return rows;
}

function snapshot() {
  return {kept_intervals: clone(project.kept_intervals), audio_restores: clone(project.audio_restores || []),
    silence_cuts: clone(project.silence_cuts || []), texts: project.transcript.map(x => x.text),
    segments: clone(project.segments), reviewMarks: [...reviewMarks]};
}

function restoreSnapshot(saved) {
  const time = mode === 'edited' ? sourceAtOutputTime(video.currentTime) : video.currentTime;
  const structureChanged = saved.segments && (saved.segments.length !== project.segments.length ||
    saved.segments.some((row, index) => project.segments[index]?.id !== row.id));
  project.kept_intervals = saved.kept_intervals;
  project.audio_restores = saved.audio_restores || [];
  project.silence_cuts = saved.silence_cuts || [];
  project.segments = saved.segments || autoSegments();
  if (structureChanged) reviewMarks = new Set(saved.reviewMarks || []);
  project.transcript.forEach((token, i) => token.text = saved.texts[i]);
  buildCharacterUnits();
  selectedCharacters = [];
  selectedCharAnchor = null;
  typingSnapshots.clear();
  expandedSegments = new Set([...expandedSegments].filter(id => project.segments.some(row => row.id === id)));
  renderAll();
  if (structureChanged) scheduleReviewMarkSave();
  scheduleSave();
  setMode('live', time);
}

function renderSelection() {
  const bounds = selectedBounds();
  $('removeRight').disabled = !bounds;
  $('restoreRight').disabled = !bounds;
  $('undoBtn').disabled = !undo.length;
  $('redoBtn').disabled = !redo.length;
  $('pickSummary').textContent = bounds
    ? `已选 ${selectedCharacters.length} 个字 · 原片 ${fmtPrecise(bounds[0])}—${fmtPrecise(bounds[1])}；时间仅作候选`
    : '点字或拖选只会选中；必须再点“删除选中字”才删除。选中一字按回车拆句';
  const bar = $('selectedBar');
  if (bounds) {
    bar.style.display = 'block';
    bar.style.left = `${bounds[0] / project.source_duration * 100}%`;
    bar.style.width = `${(bounds[1] - bounds[0]) / project.source_duration * 100}%`;
  } else bar.style.display = 'none';
}

function segmentStatus(segment) {
  const length = segment.end - segment.start;
  const kept = effectiveIntervals().reduce((total, [a, b]) =>
    total + Math.max(0, Math.min(b, segment.end) - Math.max(a, segment.start)), 0);
  if (kept < 0.03) return 'deleted';
  if (length - kept < 0.03) return 'kept';
  return 'mixed';
}

function buildCharacterUnits() {
  characterUnits = [];
  for (let tokenIndex = 0; tokenIndex < project.transcript.length; tokenIndex++) {
    const token = project.transcript[tokenIndex];
    const characters = Array.from(token.text);
    for (let charIndex = 0; charIndex < characters.length; charIndex++) {
      const start = token.start + (token.end - token.start) * charIndex / characters.length;
      const end = token.start + (token.end - token.start) * (charIndex + 1) / characters.length;
      characterUnits.push({ordinal: characterUnits.length, tokenIndex, charIndex,
        char: characters[charIndex], start, end});
    }
  }
}

function selectedBounds() {
  if (!selectedCharacters.length) return null;
  let start = Math.min(...selectedCharacters.map(unit => unit.start));
  let end = Math.max(...selectedCharacters.map(unit => unit.end));
  if (end - start < 0.04) {
    const midpoint = (start + end) / 2;
    start = Math.max(0, midpoint - 0.02);
    end = Math.min(project.source_duration, midpoint + 0.02);
  }
  return [start, end];
}

function paintCharacterSelection() {
  for (const node of document.querySelectorAll('.segment-text .word.active')) node.classList.remove('active');
  for (const unit of selectedCharacters) {
    const node = document.querySelector(`.segment-text .word[data-ordinal="${unit.ordinal}"]`);
    if (node) node.classList.add('active');
  }
}

function chooseCharacters(first, last, seek = false) {
  const lo = Math.min(first, last), hi = Math.max(first, last);
  selectedCharacters = characterUnits.slice(lo, hi + 1);
  selected = [];
  selectedCharAnchor = first;
  paintCharacterSelection();
  renderSelection();
  if (seek && selectedCharacters.length) {
    setMode('source'); video.currentTime = Math.max(0, selectedCharacters[0].start - 0.15);
    setWaveCenter(selectedCharacters[0].start);
  }
}

function wireCharacterDragging() {
  const transcript = $('transcript');
  const wordAt = (x, y) => {
    const node = document.elementFromPoint(x, y)?.closest?.('.segment-text .word');
    return node && transcript.contains(node) ? node : null;
  };
  transcript.addEventListener('pointerdown', event => {
    if (event.pointerType === 'touch' || event.button !== 0) return;
    const word = event.target.closest?.('.segment-text .word');
    if (!word) return;
    event.preventDefault();
    const ordinal = Number(word.dataset.ordinal);
    if (mode === 'edited') return;
    characterDrag = {
      pointerId: event.pointerId,
      start: event.shiftKey && selectedCharAnchor !== null ? selectedCharAnchor : ordinal,
      end: ordinal,
      moved: false,
    };
    transcript.setPointerCapture(event.pointerId);
    chooseCharacters(characterDrag.start, ordinal);
  });
  transcript.addEventListener('pointermove', event => {
    if (!characterDrag || characterDrag.pointerId !== event.pointerId) return;
    const word = wordAt(event.clientX, event.clientY);
    if (!word) return;
    const ordinal = Number(word.dataset.ordinal);
    if (ordinal === characterDrag.end) return;
    characterDrag.end = ordinal;
    characterDrag.moved = true;
    chooseCharacters(characterDrag.start, ordinal);
  });
  transcript.addEventListener('pointerup', event => {
    if (!characterDrag || characterDrag.pointerId !== event.pointerId) return;
    const drag = characterDrag;
    characterDrag = null;
    const word = wordAt(event.clientX, event.clientY);
    const end = word ? Number(word.dataset.ordinal) : drag.end;
    chooseCharacters(drag.start, end, !drag.moved && drag.start === end);
    word?.focus({preventScroll: true});
    // The browser fires click after pointerup; it must not replace this range.
    suppressCharacterClick = true;
    setTimeout(() => {suppressCharacterClick = false;}, 0);
    if (transcript.hasPointerCapture(event.pointerId)) transcript.releasePointerCapture(event.pointerId);
  });
  transcript.addEventListener('pointercancel', event => {
    if (characterDrag?.pointerId === event.pointerId) characterDrag = null;
  });
  transcript.addEventListener('dblclick', event => {
    if (mode === 'edited') return;
    const word = wordAt(event.clientX, event.clientY);
    if (!word) return;
    event.preventDefault();
    const unit = characterUnits[Number(word.dataset.ordinal)];
    if (unit) correctCharacter(unit);
  });
}

function correctCharacter(unit) {
  const token = project.transcript[unit.tokenIndex];
  const corrected = window.prompt('校对这一识别片段（不会改变音画时间）', token.text);
  if (corrected === null || !corrected.trim() || corrected === token.text) return;
  const segment = project.segments.find(row => row.first <= unit.tokenIndex && unit.tokenIndex <= row.last);
  const before = segment ? sourceText(segment) : null;
  pushUndo();
  token.text = corrected;
  if (segment && segment.text === before) delete segment.text;
  buildCharacterUnits(); selectedCharacters = []; selectedCharAnchor = null;
  renderAll(); scheduleSave();
  toast('已校对文字；原片时间没有自动变化，请试听确认');
}

function splitSentenceAfterCharacter(index) {
  const segment = project.segments[index];
  const unit = selectedCharacters.at(-1);
  if (!segment || !unit || unit.tokenIndex < segment.first || unit.tokenIndex >= segment.last) {
    toast('先点本句中间的一个字，再按回车；句尾不能再拆'); return;
  }
  const boundaryToken = unit.tokenIndex;
  const before = project.transcript[boundaryToken], after = project.transcript[boundaryToken + 1];
  const candidate = (before.end + after.start) / 2;
  const boundary = Math.max(segment.start + 0.03, Math.min(segment.end - 0.03, candidate));
  if (boundary <= segment.start || boundary >= segment.end) {toast('这里没有可用的时间边界'); return;}
  pushUndo();
  const left = {id: segmentId(), first: segment.first, last: boundaryToken,
    start: segment.start, end: +boundary.toFixed(3)};
  const right = {id: segmentId(), first: boundaryToken + 1, last: segment.last,
    start: +boundary.toFixed(3), end: segment.end};
  if (segment.text !== undefined && segment.text !== sourceText(segment)) {
    const source = sourceText(segment), prefix = project.transcript.slice(segment.first, boundaryToken + 1).map(x => x.text).join('');
    const offset = Math.round(prefix.length / Math.max(1, source.length) * segment.text.length);
    left.text = segment.text.slice(0, offset); right.text = segment.text.slice(offset);
  }
  project.segments.splice(index, 1, left, right);
  if (reviewMarks.delete(segment.id)) {
    reviewMarks.add(left.id); reviewMarks.add(right.id);
    reviewMarkCursorId = left.id;
    scheduleReviewMarkSave();
  }
  expandedSegments.add(left.id); expandedSegments.add(right.id);
  selectedCharacters = []; selectedCharAnchor = null;
  renderAll(); scheduleSave();
  toast(`已拆成两段，候选切点 ${fmtPrecise(boundary)}；可在波形中校准`);
}

function mergeWithPrevious(index) {
  if (index < 1) return;
  const left = project.segments[index - 1], right = project.segments[index];
  pushUndo();
  const joined = {id: segmentId(), first: left.first, last: right.last,
    start: left.start, end: right.end};
  if (left.text !== undefined && left.text !== sourceText(left) || right.text !== undefined && right.text !== sourceText(right))
    joined.text = segmentText(left) + segmentText(right);
  project.segments.splice(index - 1, 2, joined);
  if (reviewMarks.delete(left.id) || reviewMarks.delete(right.id)) {
    reviewMarks.delete(left.id); reviewMarks.delete(right.id);
    reviewMarks.add(joined.id);
    reviewMarkCursorId = joined.id;
    scheduleReviewMarkSave();
  }
  expandedSegments.add(joined.id);
  selectedCharacters = []; selectedCharAnchor = null;
  renderAll(); scheduleSave();
  toast('已合并句段；原有音画保留／删除决定未变');
}

function mutateAudioRange(kind, a, b) {
  if (b - a < 0.03) return;
  if (kind === 'cut') project.silence_cuts = add(project.silence_cuts || [], a, b);
  else {
    project.silence_cuts = subtract(project.silence_cuts || [], a, b);
    project.audio_restores = add(project.audio_restores || [], a, b);
  }
}

function changeSegmentDecision(index, kind) {
  const segment = project.segments[index];
  if (!segment) return;
  pushUndo();
  const [a, b] = [segment.start, segment.end];
  if (kind === 'cut') {
    project.kept_intervals = subtract(project.kept_intervals, a, b);
    project.audio_restores = subtract(project.audio_restores || [], a, b);
    project.silence_cuts = add(project.silence_cuts || [], a, b);
  } else {
    project.kept_intervals = add(project.kept_intervals, a, b);
    project.silence_cuts = subtract(project.silence_cuts || [], a, b);
  }
  renderAll(); scheduleSave(); setMode('live', a);
  toast(kind === 'cut' ? '已删除这句对应音画' : '已保留这句对应音画；可拖波形边界精修');
}

function moveSegmentBoundary(index, side, target) {
  const row = project.segments[index];
  const previous = project.segments[index - 1], next = project.segments[index + 1];
  if (!row) return;
  const old = row[side];
  const sharesPrevious = previous && Math.abs(previous.end - old) < 0.03;
  const sharesNext = next && Math.abs(next.start - old) < 0.03;
  const min = side === 'start' ? Math.max(0, previous ? (sharesPrevious ? previous.start + 0.03 : previous.end) : 0) : row.start + 0.03;
  const max = side === 'end' ? Math.min(project.source_duration, next ? (sharesNext ? next.end - 0.03 : next.start) : project.source_duration) : row.end - 0.03;
  const value = +Math.max(min, Math.min(max, target)).toFixed(3);
  if (Math.abs(value - old) < 0.025) return;
  const probe = side === 'start' ? Math.min(row.end - 0.01, old + 0.02) : Math.max(row.start + 0.01, old - 0.02);
  const edgeKept = isInAudio(probe);
  pushUndo();
  row[side] = value;
  if (side === 'start' && sharesPrevious) previous.end = value;
  if (side === 'end' && sharesNext) next.start = value;
  const a = Math.min(old, value), b = Math.max(old, value);
  if (edgeKept) mutateAudioRange(value < old && side === 'start' || value > old && side === 'end' ? 'restore' : 'cut', a, b);
  else mutateAudioRange(value < old && side === 'start' || value > old && side === 'end' ? 'cut' : 'restore', a, b);
  renderAll(); scheduleSave(); setMode('live', a);
  toast(`边界已调到 ${fmtPrecise(value)}，蓝红音画区同步更新`);
}

function segmentWindow(segment) {
  return [Math.max(0, segment.start - 2), Math.min(project.source_duration, segment.end + 2)];
}

function currentSourceTime() {
  return mode === 'edited' ? sourceAtOutputTime(video.currentTime) : video.currentTime;
}

function outputTimeAtSource(sourceTime) {
  let elapsed = 0;
  for (const [start, end] of effectiveIntervals()) {
    if (sourceTime <= start) return elapsed;
    if (sourceTime < end) return elapsed + sourceTime - start;
    elapsed += end - start;
  }
  return elapsed;
}

function keptTimeInSentence(segment, preferredTime = segment.start) {
  const intervals = effectiveIntervals();
  for (const [start, end] of intervals) {
    const left = Math.max(start, segment.start), right = Math.min(end, segment.end);
    if (right <= left) continue;
    if (preferredTime < right) return Math.max(left, preferredTime);
  }
  const first = intervals.find(([start, end]) => start < segment.end && end > segment.start);
  return first ? Math.max(first[0], segment.start) : null;
}

async function jumpToSentence(index, preferredTime = null) {
  const segment = project.segments[index];
  if (!segment) return;
  if (mode !== 'edited') {
    await playSentence(index);
    return;
  }
  if (!previewUrl || previewRevision !== project.revision || dirty) {
    toast('剪辑后视频已过期，请重新点“剪辑后视频”生成预览');
    return;
  }
  const sourceTime = keptTimeInSentence(segment, preferredTime ?? segment.start);
  if (sourceTime === null) {
    toast('这句话已全部删除，成片中没有对应画面');
    return;
  }
  activeSentencePlayback = null;
  if (segmentPlaybackFrame !== null) cancelAnimationFrame(segmentPlaybackFrame);
  segmentPlaybackFrame = null;
  followedSegmentId = segment.id;
  video.currentTime = outputTimeAtSource(sourceTime);
  scrollToSegment(segment);
  refreshSentencePlayButtons();
  try {await video.play();} catch (error) {toast('浏览器未能从这句话播放剪辑后视频');}
}

function deletedRanges(segment) {
  const ranges = [], kept = effectiveIntervals();
  let cursor = segment.start;
  for (const [a, b] of kept) {
    const left = Math.max(segment.start, a), right = Math.min(segment.end, b);
    if (right <= left) continue;
    if (left - cursor >= 0.03) ranges.push([cursor, left]);
    cursor = Math.max(cursor, right);
  }
  if (segment.end - cursor >= 0.03) ranges.push([cursor, segment.end]);
  return ranges;
}

function segmentTimeAt(canvas, segment, event) {
  const [a, b] = segmentWindow(segment), rect = canvas.getBoundingClientRect();
  return Math.max(a, Math.min(b, a + (event.clientX - rect.left) / rect.width * (b - a)));
}

function drawSegmentWave(canvas, segment, selectedRange, hoverTime, playheadTime = null) {
  const width = Math.max(1, canvas.clientWidth), height = 96, dpr = window.devicePixelRatio || 1;
  canvas.width = Math.round(width * dpr); canvas.height = Math.round(height * dpr);
  const g = canvas.getContext('2d'); g.scale(dpr, dpr);
  const [start, end] = segmentWindow(segment), span = end - start;
  const xAt = t => (t - start) / span * width;
  g.fillStyle = '#263346'; g.fillRect(0, 0, width, height);
  g.fillStyle = '#813d49'; g.fillRect(xAt(segment.start), 0, xAt(segment.end) - xAt(segment.start), height);
  g.fillStyle = '#2d659c';
  for (const [a, b] of effectiveIntervals()) {
    const left = Math.max(segment.start, a), right = Math.min(segment.end, b);
    if (right > left) g.fillRect(xAt(left), 0, xAt(right) - xAt(left), height);
  }
  if (selectedRange) {
    g.fillStyle = '#e8bd4c88';
    g.fillRect(xAt(selectedRange[0]), 0, xAt(selectedRange[1]) - xAt(selectedRange[0]), height);
  }
  g.strokeStyle = '#8ca5bd'; g.lineWidth = 1; g.beginPath();
  g.moveTo(0, height / 2); g.lineTo(width, height / 2); g.stroke();
  if (waveData) {
    g.strokeStyle = '#b5e6d9'; g.lineWidth = 1.25; g.beginPath();
    for (let x = 0; x < width; x += 2) {
      const lo = Math.max(0, Math.floor((start + x / width * span) / waveData.step));
      const hi = Math.min(waveData.samples.length, Math.max(lo + 1, Math.ceil((start + (x + 2) / width * span) / waveData.step)));
      let peak = 0; for (let i = lo; i < hi; i++) peak = Math.max(peak, waveData.samples[i] || 0);
      const amp = Math.max(1, peak * 32);
      g.moveTo(x, height / 2 - amp); g.lineTo(x, height / 2 + amp);
    }
    g.stroke();
  }
  for (const [time, label] of [[segment.start, '起'], [segment.end, '止']]) {
    const x = xAt(time); g.strokeStyle = '#ffcf68'; g.lineWidth = 2; g.beginPath();
    g.moveTo(x, 1); g.lineTo(x, height - 14); g.stroke();
    g.fillStyle = '#ffcf68'; g.fillRect(x - 5, 3, 10, 13);
    g.fillStyle = '#172033'; g.font = 'bold 10px sans-serif'; g.fillText(label, x - 5, 13);
  }
  for (const [left, right] of deletedRanges(segment)) {
    for (const edge of [left, right]) {
      if (edge <= segment.start + 0.03 || edge >= segment.end - 0.03) continue;
      const x = xAt(edge);
      g.strokeStyle = '#e8f2ff'; g.lineWidth = 1.5; g.beginPath();
      g.moveTo(x, height - 32); g.lineTo(x, height - 4); g.stroke();
      g.fillStyle = '#e8f2ff'; g.fillRect(x - 7, height - 21, 14, 17);
      g.fillStyle = '#263346'; g.font = 'bold 12px sans-serif'; g.fillText('↔', x - 6, height - 7);
    }
  }
  if (Number.isFinite(playheadTime) && playheadTime >= start && playheadTime <= end) {
    const x = xAt(playheadTime);
    g.strokeStyle = '#ff5269'; g.lineWidth = 2; g.beginPath();
    g.moveTo(x, 0); g.lineTo(x, height); g.stroke();
    g.fillStyle = '#ff5269'; g.beginPath();
    g.moveTo(x - 6, 0); g.lineTo(x + 6, 0); g.lineTo(x, 9); g.fill();
    const label = `播放 ${fmtPrecise(playheadTime)}`;
    g.font = 'bold 11px sans-serif';
    const labelWidth = g.measureText(label).width + 10;
    const labelX = Math.max(2, Math.min(width - labelWidth - 2, x + 7));
    g.fillStyle = '#fff2f3'; g.fillRect(labelX, height - 20, labelWidth, 17);
    g.fillStyle = '#a52b3b'; g.fillText(label, labelX + 5, height - 7);
  }
  if (hoverTime !== null) {
    const x = xAt(hoverTime); g.strokeStyle = '#f4f6fa'; g.lineWidth = 1;
    g.beginPath(); g.moveTo(x, 0); g.lineTo(x, height - 12); g.stroke();
    const label = fmtPrecise(hoverTime); g.font = '11px sans-serif';
    const labelWidth = g.measureText(label).width + 10;
    const labelX = Math.max(2, Math.min(width - labelWidth - 2, x + 6));
    g.fillStyle = '#f4f6fa'; g.fillRect(labelX, 2, labelWidth, 17);
    g.fillStyle = '#19283a'; g.fillText(label, labelX + 5, 14);
  }
}

function refreshSegmentPlayheads() {
  if (!project) return;
  const time = currentSourceTime();
  for (const canvas of document.querySelectorAll('.segment-wave')) {
    const id = canvas.closest('.segment-card')?.dataset.segmentId;
    const segment = project.segments.find(row => row.id === id);
    if (!segment) continue;
    const [start, end] = segmentWindow(segment);
    const visible = time >= start && time <= end;
    if (!visible && canvas.dataset.hadPlayhead !== '1') continue;
    drawSegmentWave(canvas, segment, segmentSelections.get(id) || null,
      segmentHoverTimes.get(id) ?? null, visible ? time : null);
    canvas.dataset.hadPlayhead = visible ? '1' : '0';
  }
}

function startSmoothPlayhead() {
  if (smoothPlayheadFrame !== null) return;
  const tick = () => {
    refreshSegmentPlayheads();
    if (video.paused || video.ended) {smoothPlayheadFrame = null; return;}
    smoothPlayheadFrame = requestAnimationFrame(tick);
  };
  smoothPlayheadFrame = requestAnimationFrame(tick);
}

function moveDeletedBoundary(index, edge, target) {
  const segment = project.segments[index];
  if (!segment) return;
  const [left, right] = edge.range;
  const old = edge.time;
  const minimum = edge.side === 'start' ? segment.start : left + 0.03;
  const maximum = edge.side === 'start' ? right - 0.03 : segment.end;
  const value = +Math.max(minimum, Math.min(maximum, target)).toFixed(3);
  if (Math.abs(value - old) < 0.03) return;
  const kind = edge.side === 'start' ? (value < old ? 'cut' : 'restore') : (value > old ? 'cut' : 'restore');
  const changed = editAudioRange(kind, Math.min(old, value), Math.max(old, value));
  if (!changed) {toast('删除区边界没有发生有效变化'); return;}
  segmentSelections.delete(segment.id);
  renderAll();
  setMode('live', Math.min(old, value));
  toast(`已拖动红色删除区${edge.side === 'start' ? '左' : '右'}边界到 ${fmtPrecise(value)}；当前剪辑已更新`);
}

function wireSegmentWave(index, canvas, note, scale, partCut, partKeep) {
  const segment = project.segments[index];
  const [windowStart, windowEnd] = segmentWindow(segment);
  const draw = (hover = null) => drawSegmentWave(canvas, segment,
    segmentSelections.get(segment.id) || null, hover,
    video ? currentSourceTime() : null);
  const updateButtons = () => {
    const range = segmentSelections.get(segment.id);
    const valid = !!range && range[1] - range[0] >= 0.03;
    partCut.disabled = !valid; partKeep.disabled = !valid;
  };
  scale.textContent = `${fmtPrecise(windowStart)}　← 前后参照 2 秒 →　${fmtPrecise(windowEnd)}`;
  updateButtons(); draw();
  let drag = null;
  canvas.onpointerdown = event => {
    event.preventDefault();
    if (!video.paused) video.pause();
    const time = segmentTimeAt(canvas, segment, event);
    const rect = canvas.getBoundingClientRect();
    const pixel = t => (t - windowStart) / (windowEnd - windowStart) * rect.width;
    const pointerX = event.clientX - rect.left;
    const nearStart = Math.abs(pointerX - pixel(segment.start)) <= 10;
    const nearEnd = Math.abs(pointerX - pixel(segment.end)) <= 10;
    let redEdge = null, closest = Infinity;
    if (!nearStart && !nearEnd) {
      for (const range of deletedRanges(segment)) {
        for (const [side, edgeTime] of [['start', range[0]], ['end', range[1]]]) {
          if (edgeTime <= segment.start + 0.03 || edgeTime >= segment.end - 0.03) continue;
          const distance = Math.abs(pointerX - pixel(edgeTime));
          if (distance <= 10 && distance < closest) {
            closest = distance; redEdge = {side, time: edgeTime, range};
          }
        }
      }
    }
    drag = {kind: nearStart ? 'segment-start' : nearEnd ? 'segment-end' : redEdge ? 'deleted-edge' : 'select',
      from: time, edge: redEdge};
    canvas.setPointerCapture(event.pointerId);
  };
  canvas.onpointermove = event => {
    const time = segmentTimeAt(canvas, segment, event);
    segmentHoverTimes.set(segment.id, time);
    if (!drag) {
      const rect = canvas.getBoundingClientRect();
      const pointerX = event.clientX - rect.left;
      const pixel = t => (t - windowStart) / (windowEnd - windowStart) * rect.width;
      const nearSentence = Math.abs(pointerX - pixel(segment.start)) <= 10 || Math.abs(pointerX - pixel(segment.end)) <= 10;
      const nearDeleted = deletedRanges(segment).some(([a, b]) => [a, b].some(edge =>
        edge > segment.start + 0.03 && edge < segment.end - 0.03 && Math.abs(pointerX - pixel(edge)) <= 10));
      canvas.style.cursor = nearSentence || nearDeleted ? 'ew-resize' : 'crosshair';
      if (nearDeleted && !nearSentence) note.textContent = '拖白色小柄可左右调整红色删除区；松手后才会修改剪辑。';
    }
    if (drag?.kind === 'select') {
      const a = Math.min(drag.from, time), b = Math.max(drag.from, time);
      segmentSelections.set(segment.id, [a, b]);
      note.textContent = `黄色选区 ${fmtPrecise(a)}—${fmtPrecise(b)}；目前只是选中，点红色“确认删除选区”才会删除`;
      updateButtons();
    } else if (drag?.kind === 'deleted-edge') {
      note.textContent = `红色删除区${drag.edge.side === 'start' ? '左' : '右'}边界拖到 ${fmtPrecise(time)}；松手后更新`;
    } else if (drag) {
      note.textContent = `本句${drag.kind === 'segment-start' ? '起' : '止'}点候选 ${fmtPrecise(time)}；松手后更新`;
    }
    draw(time);
  };
  canvas.onpointerleave = () => {if (!drag) {segmentHoverTimes.delete(segment.id); canvas.style.cursor = 'crosshair'; draw();}};
  canvas.onpointerup = event => {
    if (!drag) return;
    const time = segmentTimeAt(canvas, segment, event), action = drag;
    drag = null;
    if (action.kind === 'segment-start' || action.kind === 'segment-end')
      moveSegmentBoundary(index, action.kind === 'segment-start' ? 'start' : 'end', time);
    else if (action.kind === 'deleted-edge') moveDeletedBoundary(index, action.edge, time);
    else if (Math.abs(time - action.from) < 0.03) {
      segmentSelections.delete(segment.id); updateButtons();
      note.textContent = `指针 ${fmtPrecise(time)}；拖选只是标黄，尚未删除`;
      setMode('source'); video.currentTime = time; draw(time);
    } else {
      updateButtons(); draw(time);
    }
  };
  canvas.onpointercancel = () => {drag = null; draw();};
}

function applySegmentSelection(index, kind) {
  const row = project.segments[index], range = row && segmentSelections.get(row.id);
  if (!range || range[1] - range[0] < 0.03) {toast('先在这句的波形中拖选至少 0.03 秒'); return;}
  const changed = editAudioRange(kind, ...range);
  if (changed) {segmentSelections.delete(row.id); renderAll(); setMode('live', range[0]); toast(kind === 'cut' ? '已删除选中音画，红色区已更新；逐字文字未变' : '已恢复选中音画，蓝色区已更新；逐字文字未变');}
  else toast(kind === 'cut' ? '选区已经删除' : '选区已经保留');
}

function sentencePauseCandidates(segment) {
  if (!waveData || !waveData.samples || !waveData.step) return [];
  const samples = waveData.samples, step = waveData.step, result = [];
  const first = Math.max(0, Math.floor(segment.start / step));
  const last = Math.min(samples.length, Math.ceil(segment.end / step));
  let quietStart = null;
  const addCandidate = endIndex => {
    if (quietStart === null) return;
    const a = Math.max(segment.start + 0.1, quietStart * step + 0.1);
    const b = Math.min(segment.end - 0.1, endIndex * step - 0.1);
    if (b - a >= 0.2 && effectiveIntervals().some(([left, right]) => left <= a + 0.02 && right >= b - 0.02))
      result.push([+a.toFixed(2), +b.toFixed(2)]);
    quietStart = null;
  };
  for (let i = first; i <= last; i++) {
    if (i < last && samples[i] < 0.03) {
      if (quietStart === null) quietStart = i;
    } else addCandidate(i);
  }
  return result;
}

function selectNextSentencePause(segment, canvas, note, partCut, partKeep) {
  const candidates = sentencePauseCandidates(segment);
  if (!candidates.length) {toast('本句没有检测到新的明显停顿；仍可在波形上手动拖选'); return;}
  const previous = segmentSelections.get(segment.id);
  const next = candidates.find(([a]) => a > (previous?.[0] ?? segment.start) + 0.05) || candidates[0];
  segmentSelections.set(segment.id, next);
  partCut.disabled = false; partKeep.disabled = false;
  note.textContent = `候选停顿 ${fmtPrecise(next[0])}—${fmtPrecise(next[1])}；已标黄，试听后点“确认删除选区”，文字不会跟着删除`;
  drawSegmentWave(canvas, segment, next, null, currentSourceTime());
}

function refreshSentencePlayButtons() {
  for (const button of document.querySelectorAll('[data-sentence-play]')) {
    const same = activeSentencePlayback && !activeSentencePlayback.finished &&
      button.dataset.sentenceId === activeSentencePlayback.id &&
      button.dataset.sentenceKind === activeSentencePlayback.kind &&
      mode === (activeSentencePlayback.kind === 'edited' ? 'edited' : 'source');
    const edited = button.dataset.sentenceKind === 'edited';
    button.textContent = same && !video.paused ? '⏸ 暂停' : same ? '▶ 继续' : edited ? '▶ 播放剪后' : mode === 'edited' ? '▶ 从此句播放' : '▶ 播放原片';
    button.setAttribute('aria-pressed', same && !video.paused ? 'true' : 'false');
  }
}

function finishSentencePlayback() {
  const active = activeSentencePlayback;
  if (!active || active.finished) return;
  active.finished = true;
  if (segmentPlaybackFrame !== null) cancelAnimationFrame(segmentPlaybackFrame);
  segmentPlaybackFrame = null;
  video.pause();
  // Keep the playhead inside this sentence so the next row does not take focus.
  video.currentTime = Math.max(active.start, active.end - 0.02);
  refreshSentencePlayButtons();
}

// The global live preview skips cuts across the whole film. Sentence playback
// uses the same intervals but cannot jump into the following sentence.
const globalLivePreviewTick = livePreviewTick;
livePreviewTick = function () {
  const active = activeSentencePlayback;
  if (!active || active.kind !== 'edited' || active.finished || mode !== 'live') {
    globalLivePreviewTick(); return;
  }
  if (video.paused) {stopLivePreview(); return;}
  if (video.currentTime >= active.end - 0.015) {finishSentencePlayback(); return;}
  const next = effectiveIntervals().find(([a, b]) =>
    b > active.start && a < active.end && b > video.currentTime + 0.015);
  if (!next) {finishSentencePlayback(); return;}
  if (video.currentTime < next[0] - 0.015) video.currentTime = Math.max(active.start, next[0]);
  liveFrame = requestAnimationFrame(livePreviewTick);
};

async function playSentence(index, edited = false) {
  const row = project.segments[index]; if (!row) return;
  const kind = edited ? 'edited' : 'source';
  const active = activeSentencePlayback;
  if (active && active.id === row.id && active.kind === kind && !active.finished &&
      mode === (edited ? 'edited' : 'source')) {
    if (!video.paused) video.pause();
    else try {await video.play();} catch (error) {toast('浏览器未能继续播放');}
    refreshSentencePlayButtons();
    return;
  }
  if (segmentPlaybackFrame !== null) cancelAnimationFrame(segmentPlaybackFrame);
  segmentPlaybackFrame = null;
  activeSentencePlayback = null;
  if (!expandedSegments.has(row.id)) {expandedSegments.add(row.id); renderTranscript();}
  document.querySelector(`[data-segment-id="${row.id}"]`)?.scrollIntoView({block: 'nearest'});
  if (edited) {
    if (!previewUrl || previewRevision !== project.revision || dirty) {
      toast('先点上方“剪辑后视频”，生成当前剪辑的 MP4 预览'); return;
    }
    const first = keptTimeInSentence(row);
    if (first === null) {toast('本句音画已全部删除'); return;}
    setMode('edited', null, false);
    video.pause();
    if (video.readyState < 1) {
      try {await new Promise((resolve, reject) => {
        video.addEventListener('loadedmetadata', resolve, {once:true});
        video.addEventListener('error', () => reject(Error('剪辑后视频加载失败')), {once:true});
      });} catch (error) {toast(error.message); return;}
    }
    if (mode !== 'edited') return;
    video.currentTime = outputTimeAtSource(first);
  } else {
    setMode('source');
    video.pause();
    video.currentTime = row.start;
  }
  segmentPlaybackEnd = edited ? outputTimeAtSource(row.end) : Math.min(project.source_duration, row.end);
  activeSentencePlayback = {id: row.id, kind, start: video.currentTime, end: segmentPlaybackEnd, finished: false};
  refreshSentencePlayButtons();
  try {await video.play();} catch (error) {
    activeSentencePlayback = null;
    refreshSentencePlayButtons();
    toast(`浏览器未能播放${edited ? '剪后预览' : '原片'}`); return;
  }
  function tick() {
    const current = activeSentencePlayback;
    if (current?.id !== row.id || current.kind !== kind || current.finished || video.paused ||
        mode !== (edited ? 'edited' : 'source')) {segmentPlaybackFrame = null; return;}
    if (video.currentTime >= current.end - 0.015) {finishSentencePlayback(); return;}
    segmentPlaybackFrame = requestAnimationFrame(tick);
  }
  segmentPlaybackFrame = requestAnimationFrame(tick);
  refreshSentencePlayButtons();
}

function renderTranscript() {
  const box = $('transcript'), oldScroll = box.scrollTop;
  box.replaceChildren();
  let visible = 0, previousEnd = 0;
  for (let index = 0; index < project.segments.length; index++) {
    const segment = project.segments[index], status = segmentStatus(segment);
    if (filter === 'kept' && status === 'deleted') continue;
    if (filter === 'cut' && status === 'kept') continue;
    if (filter === 'marked' && !reviewMarks.has(segment.id)) continue;
    if (filter !== 'marked' && segment.start - previousEnd > 1.2) {
      const gap = document.createElement('div'); gap.className = 'segment-gap';
      gap.textContent = `⋯ ${fmtPrecise(previousEnd)}—${fmtPrecise(segment.start)} 无识别口播／候选停顿`;
      box.appendChild(gap);
    }
    const row = document.createElement('article');
    row.className = `segment-card ${status} ${reviewMarks.has(segment.id) ? 'review-marked' : ''} ${reviewMarkCursorId === segment.id ? 'review-focused' : ''}`;
    row.dataset.segmentId = segment.id;
    const top = document.createElement('div'); top.className = 'segment-top';
    const time = document.createElement('span'); time.className = 'segment-time';
    time.textContent = `${fmtPrecise(segment.start)}—${fmtPrecise(segment.end)}`;
    time.title = '原片模式播放本句；剪辑后模式从本句对应的成片位置继续播放';
    time.onclick = () => jumpToSentence(index);
    const badge = document.createElement('span'); badge.className = `segment-badge ${status}`;
    badge.textContent = status === 'kept' ? '保留' : status === 'deleted' ? '删除' : '保留＋删除';
    const mark = document.createElement('button');
    mark.className = `mark-toggle ${reviewMarks.has(segment.id) ? 'is-marked' : ''}`;
    mark.textContent = reviewMarks.has(segment.id) ? '♥ 已标注' : '♡ 标注';
    mark.title = reviewMarks.has(segment.id) ? '取消此句的复查标注' : '标注此句待复查；不改变剪辑结果';
    mark.setAttribute('aria-pressed', reviewMarks.has(segment.id) ? 'true' : 'false');
    mark.onclick = () => toggleReviewMark(index);
    const spacer = document.createElement('span'); spacer.className = 'spacer';
    const play = document.createElement('button'); play.dataset.sentencePlay = '1'; play.dataset.sentenceId = segment.id; play.dataset.sentenceKind = 'source'; play.textContent = '▶ 播放原片'; play.onclick = () => jumpToSentence(index);
    const expand = document.createElement('button');
    expand.textContent = expandedSegments.has(segment.id) ? '收起波形' : '展开波形';
    expand.onclick = () => {if (expandedSegments.has(segment.id)) expandedSegments.delete(segment.id); else expandedSegments.add(segment.id); renderTranscript();};
    top.append(time, badge, mark, spacer, play, expand);
    const text = document.createElement('div');
    text.className = 'segment-text';
    text.title = '点一个字选择，Shift＋点选择范围，拖选可跨句；双击字词校对，选中后按回车拆句';
    for (const unit of characterUnits) {
      if (unit.tokenIndex < segment.first || unit.tokenIndex > segment.last) continue;
      const kept = isKept((unit.start + unit.end) / 2);
      const uncertain = kept && !isInAudio((unit.start + unit.end) / 2);
      const span = document.createElement('span');
      span.className = `word ${kept ? 'kept' : 'cut'} ${uncertain ? 'silence' : ''} ${selectedCharacters.some(item => item.ordinal === unit.ordinal) ? 'active' : ''}`;
      span.textContent = unit.char;
      span.dataset.ordinal = unit.ordinal;
      span.tabIndex = -1;
      span.title = `原片候选 ${fmtPrecise(unit.start)}—${fmtPrecise(unit.end)} · ${kept ? '逐字决定保留' : '逐字决定删除'}${uncertain ? ' · 当前音画区与文字决定不一致' : ''}`;
      span.onclick = event => {
        if (suppressCharacterClick) return;
        if (mode === 'edited') {jumpToSentence(index, unit.start); return;}
        span.focus();
        chooseCharacters(event.shiftKey && selectedCharAnchor !== null ? selectedCharAnchor : unit.ordinal, unit.ordinal, true);
      };
      span.onkeydown = event => {
        if (event.key === 'Enter') {
          event.preventDefault(); event.stopPropagation();
          if (!selectedCharacters.some(item => item.ordinal === unit.ordinal)) chooseCharacters(unit.ordinal, unit.ordinal);
          const final = selectedCharacters.at(-1);
          const target = project.segments.findIndex(row => row.first <= final.tokenIndex && final.tokenIndex <= row.last);
          splitSentenceAfterCharacter(target);
        }
      };
      text.appendChild(span);
    }
    const strip = document.createElement('div'); strip.className = 'segment-strip';
    strip.title = '蓝色是实际保留的音画，红色是已删除的音画；点击展开波形';
    strip.onclick = () => {expandedSegments.add(segment.id); renderTranscript();};
    for (const [a, b] of effectiveIntervals()) {
      const left = Math.max(segment.start, a), right = Math.min(segment.end, b);
      if (right <= left) continue;
      const part = document.createElement('span'); part.className = 'part-keep';
      part.style.left = `${(left - segment.start) / (segment.end - segment.start) * 100}%`;
      part.style.width = `${(right - left) / (segment.end - segment.start) * 100}%`;
      strip.appendChild(part);
    }
    row.append(top, text);
    if (segment.text !== undefined && segment.text !== sourceText(segment)) {
      const correction = document.createElement('div'); correction.className = 'segment-correction';
      correction.textContent = `之前保存的整句校对稿：${segment.text}（逐字操作仍按上方识别片段和原片时间）`;
      row.appendChild(correction);
    }
    row.appendChild(strip);
    if (expandedSegments.has(segment.id)) {
      const detail = document.createElement('div'); detail.className = 'segment-detail';
      const hint = document.createElement('p'); hint.className = 'segment-hint';
      hint.textContent = '波形包含本句前后约 2 秒原片。拖选只会标黄，不会自动删除；点红色按钮才会真正删除。';
      const legend = document.createElement('div'); legend.className = 'segment-legend';
      legend.innerHTML = '<span><i class="legend-kept"></i>蓝色：成片保留</span><span><i class="legend-cut"></i>红色：已删除</span><span><i class="legend-context"></i>深灰：前后参照</span><span><i class="legend-handle"></i>黄色：本句边界／待处理选区</span><span><i class="legend-deleted-edge"></i>白色小柄：拖动红区边界</span><span><i class="legend-playhead"></i>红色细线：播放位置</span>';
      const canvas = document.createElement('canvas'); canvas.className = 'segment-wave';
      const scale = document.createElement('div'); scale.className = 'segment-scale';
      const note = document.createElement('span'); note.className = 'selection-note';
      note.textContent = '先在波形中拖选一段，出现黄色选区；这一步不会修改剪辑。';
      const editedPlay = document.createElement('button'); editedPlay.dataset.sentencePlay = '1'; editedPlay.dataset.sentenceId = segment.id; editedPlay.dataset.sentenceKind = 'edited'; editedPlay.textContent = '▶ 播放剪后'; editedPlay.title = '只播放当前这句已保留的音画，到句尾自动停止；再次点击可暂停或继续'; editedPlay.disabled = status === 'deleted'; editedPlay.onclick = () => playSentence(index, true);
      const wholeCut = document.createElement('button'); wholeCut.className = 'danger'; wholeCut.textContent = '删整句'; wholeCut.title = '把本句的文字决定及对应音画一起标为删除'; wholeCut.onclick = () => changeSegmentDecision(index, 'cut');
      const wholeKeep = document.createElement('button'); wholeKeep.textContent = '保留整句'; wholeKeep.title = '把本句的文字决定及对应音画一起标为保留'; wholeKeep.onclick = () => changeSegmentDecision(index, 'restore');
      const partCut = document.createElement('button'); partCut.className = 'danger confirm-delete'; partCut.textContent = '确认删除选区'; partCut.title = '拖选只是选择；点击这里才真正删除该段音画，逐字决定不变'; partCut.onclick = () => applySegmentSelection(index, 'cut');
      const partKeep = document.createElement('button'); partKeep.className = 'confirm-keep'; partKeep.textContent = '恢复选区'; partKeep.title = '恢复波形中拖选的音画，逐字决定不变'; partKeep.onclick = () => applySegmentSelection(index, 'restore');
      const findPause = document.createElement('button'); findPause.textContent = '找句内停顿'; findPause.title = '从本机波形寻找下一处未删除的候选停顿；只选中，不自动剪掉音画或字'; findPause.onclick = () => selectNextSentencePause(segment, canvas, note, partCut, partKeep);
      const merge = document.createElement('button'); merge.textContent = '并上句'; merge.title = '把本句与上一句合并成一段，保留原有音画决定'; merge.disabled = index === 0; merge.onclick = () => mergeWithPrevious(index);
      const actionRow = (label, ...buttons) => {const line = document.createElement('div'); line.className = 'segment-action-row'; const name = document.createElement('strong'); name.textContent = label; line.append(name, ...buttons); return line;};
      const help = document.createElement('p'); help.className = 'segment-help';
      help.innerHTML = '<b>怎么用：</b>“找句内停顿”只标黄候选，不改文字。试听确认后点红色“确认删除选区”才会删除音画；红区内白色小柄可调整范围。上方逐字按钮改文字和对应音画；“整句”改整段；“并上句”只改分段。';
      detail.append(hint, legend, canvas, scale, note,
        actionRow('选区', findPause, partCut, partKeep), actionRow('试听', editedPlay),
        actionRow('整句', wholeCut, wholeKeep), actionRow('分段', merge), help);
      row.appendChild(detail);
      box.appendChild(row); wireSegmentWave(index, canvas, note, scale, partCut, partKeep);
    } else box.appendChild(row);
    previousEnd = segment.end; visible++;
  }
  box.scrollTop = oldScroll;
  $('wordCount').textContent = `${visible} 段`;
  updateReviewMarkControls();
  updatePlaybackLocator();
  const {row: current, exact: currentExact} = playbackSegment(currentSourceTime());
  if (current && currentExact) document.querySelector(`[data-segment-id="${current.id}"]`)?.classList.add('segment-now');
  refreshSentencePlayButtons();
}

function renderAll() {
  renderTimeline(); renderTranscript(); renderSelection(); renderWave();
}

function setWaveRange(a, b) {
  waveRange = [Math.max(0, Math.min(a, b)), Math.min(project.source_duration, Math.max(a, b))];
  const length = waveRange[1] - waveRange[0], valid = length >= 0.03;
  const kept = effectiveIntervals().reduce((n, [x, y]) => n + Math.max(0, Math.min(y, waveRange[1]) - Math.max(x, waveRange[0])), 0);
  $('waveSelection').textContent = `原片 ${waveRange[0].toFixed(2)}—${waveRange[1].toFixed(2)} 秒；可删除 ${kept.toFixed(2)} 秒，可恢复 ${Math.max(0, length - kept).toFixed(2)} 秒${!valid ? '；至少选 0.03 秒' : ''}`;
  for (const id of ['waveCut', 'waveRestore', 'waveAudition']) $(id).disabled = !valid;
  $('waveStartInput').value = waveRange[0].toFixed(2);
  $('waveEndInput').value = waveRange[1].toFixed(2);
  renderWave();
}

function updatePlayhead() {
  if (!project) return;
  const time = currentSourceTime();
  if (activeSentencePlayback && !activeSentencePlayback.finished &&
      mode === (activeSentencePlayback.kind === 'edited' ? 'edited' : 'source') &&
      video.currentTime >= activeSentencePlayback.end - 0.015) finishSentencePlayback();
  $('playhead').style.left = `${time / project.source_duration * 100}%`;
  renderWave();
  for (const node of document.querySelectorAll('.segment-card.segment-now')) node.classList.remove('segment-now');
  const {row, exact} = playbackSegment(time);
  updatePlaybackLocator();
  if (row && exact && !video.paused && (!activeSentencePlayback || row.id === activeSentencePlayback.id) && followedSegmentId !== row.id) {
    followedSegmentId = row.id;
    scrollToSegment(row);
  }
  if (row && exact) document.querySelector(`[data-segment-id="${row.id}"]`)?.classList.add('segment-now');
  refreshSegmentPlayheads();
}

async function saveModifications() {
  if (await save() && await saveReviewMarks()) toast(`修改和标注已保存 · 第 ${project.revision} 版`);
}

async function initV2() {
  try {
    project = await (await fetch('/api/project')).json();
    $('projectTitle').textContent = project.title || '口播视频精修';
    document.title = `${project.title || '口播视频精修'} · 文字剪辑`;
    project.silence_cuts = project.silence_cuts || [];
    project.audio_restores = project.audio_restores || [];
    project.segments = project.segments && project.segments.length ? project.segments : autoSegments();
    const markResponse = await fetch('/api/review-marks');
    if (!markResponse.ok) throw Error('无法读取复查标注');
    const markData = await markResponse.json();
    const currentIds = new Set(project.segments.map(row => row.id));
    reviewMarks = new Set(markData.ids.filter(id => currentIds.has(id)));
    reviewMarkRevision = markData.revision;
    $('markStatus').textContent = '标注已保存';
    buildCharacterUnits();
    $('saveStatus').textContent = `已保存 · 第 ${project.revision} 版`;
    const last = await (await fetch('/api/latest-export')).json();
    if (last.revision === project.revision && last.file) {
      previewUrl = last.file; previewRevision = last.revision; showVideoLink(previewUrl);
    }
    renderAll(); updatePreviewLength(); setupWave();
    try {
      const response = await fetch('/api/waveform');
      if (!response.ok) throw Error(`HTTP ${response.status}`);
      waveData = await response.json();
      setWaveCenter(project.kept_intervals[0]?.[0] || 0);
      renderTranscript();
    } catch (error) {$('waveSelection').textContent = `音轨波形加载失败：${error.message}`;}
    video.addEventListener('loadedmetadata', updatePreviewLength);
    video.addEventListener('timeupdate', updatePlayhead);
    video.addEventListener('play', () => {followedSegmentId = null; startLivePreview(); startSmoothPlayhead(); refreshSentencePlayButtons();});
    video.addEventListener('pause', () => {stopLivePreview(); refreshSentencePlayButtons();});
    video.addEventListener('seeked', updatePlayhead);
    video.addEventListener('loadedmetadata', updatePlayhead);
    $('timeline').onclick = event => {
      const rect = event.currentTarget.getBoundingClientRect();
      setMode('source'); video.currentTime = (event.clientX - rect.left) / rect.width * project.source_duration;
      setWaveCenter(video.currentTime);
    };
    $('removeRight').onclick = () => editInterval('cut');
    $('restoreRight').onclick = () => editInterval('restore');
    wireCharacterDragging();
    $('sourceMode').onclick = () => {setMode('source'); updatePlayhead();};
    $('editedMode').onclick = () => renderVideo(false, true);
    $('saveBtn').onclick = save;
    $('exportBtn').onclick = saveModifications;
    $('undoBtn').onclick = () => {if (!undo.length) return; redo.push(snapshot()); restoreSnapshot(undo.pop());};
    $('redoBtn').onclick = () => {if (!redo.length) return; undo.push(snapshot()); restoreSnapshot(redo.pop());};
    for (const [id, name] of [['allBtn', 'all'], ['cutOnlyBtn', 'cut'], ['keptOnlyBtn', 'kept'], ['markedOnlyBtn', 'marked']])
      $(id).onclick = () => {filter = name; followedSegmentId = null; renderTranscript(); updatePlayhead();};
    $('jumpToCurrent').onclick = () => {
      const {row} = playbackSegment(currentSourceTime());
      if (!row) return;
      filter = 'all'; followedSegmentId = row.id; renderTranscript(); updatePlayhead(); scrollToSegment(row);
    };
    $('prevMarkBtn').onclick = () => navigateReviewMark(-1);
    $('nextMarkBtn').onclick = () => navigateReviewMark(1);
    $('globalWaveDetails').addEventListener('toggle', () => {if ($('globalWaveDetails').open) renderWave();});
    document.addEventListener('keydown', event => {
      if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === 'z') {
        event.preventDefault(); (event.shiftKey ? $('redoBtn') : $('undoBtn')).click();
      } else if (event.key === 'Enter' && selectedCharacters.length && !['BUTTON', 'INPUT', 'TEXTAREA'].includes(document.activeElement.tagName)) {
        event.preventDefault();
        const unit = selectedCharacters.at(-1);
        const index = project.segments.findIndex(row => row.first <= unit.tokenIndex && unit.tokenIndex <= row.last);
        splitSentenceAfterCharacter(index);
      } else if (event.key === 'Delete' && selectedCharacters.length && !['INPUT', 'TEXTAREA'].includes(document.activeElement.tagName))
        $('removeRight').click();
    });
  } catch (error) {$('transcript').textContent = `无法读取本地项目：${error.message}`;}
}

initV2();
