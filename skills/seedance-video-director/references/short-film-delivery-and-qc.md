# Short Film Delivery and Quality Control

## Pre-Delivery Checklist

Run every check before finalizing any short film prompt:

### 1. Character Consistency Audit
- [ ] Every named character has complete physical description
- [ ] Same face, build, and features across all shots
- [ ] Same wardrobe within each scene/timeframe
- [ ] Wardrobe changes only at declared scene breaks
- [ ] Distinguishing marks (scars, tattoos) present in all relevant shots
- [ ] Reference image identities properly locked (@Image N → Character ID)
- [ ] Multi-character scenes track exact positions of all characters
- [ ] Character count remains constant (no duplicating, merging, disappearing)
- [ ] Creature/non-human characters have consistent design and scale

### 2. Camera and Cinematography Audit
- [ ] Every shot has specified: shot size, camera angle, camera movement
- [ ] Camera movements are motivated (following action, revealing information)
- [ ] Lens choices match genre and emotional intent
- [ ] No impossible camera positions that break immersion (unless genre permits)
- [ ] Transitions specified: hard cut, match cut, continuous, cut to black
- [ ] Shot count matches declared count
- [ ] No static shots > 3s without active speech or visible action (genre-dependent)
- [ ] Depth of field specified where emotionally relevant

### 3. Timing and Pacing Audit
- [ ] Total shot/scene durations sum exactly to declared duration
- [ ] No timecode gaps or overlaps
- [ ] Pacing appropriate for genre (action: 2-3s/beat, drama: 3-5s/beat)
- [ ] Every 4-6s introduces new visual or narrative information
- [ ] Continuous-take films have no dead time > 2s
- [ ] Action sequences show escalation, not repetition

### 4. Action and Physics Audit
- [ ] Every physical action shows start, execution, AND completion state
- [ ] Jumps show takeoff, flight, landing with impact absorption
- [ ] Characters have realistic weight and momentum
- [ ] Contact/grip shows realistic skin compression and strain
- [ ] Multi-character fights: max 2 active fighters per shot, others positioned
- [ ] Chase sequences maintain spatial clarity (who is where)
- [ ] Environmental destruction persists across subsequent shots
- [ ] Falling objects follow gravity, thrown objects follow arcs

### 5. Environment and World-Building Audit
- [ ] Every scene has specific location, time, weather
- [ ] 5+ environmental details per outdoor scene
- [ ] Architecture, props, lighting consistent within each scene
- [ ] Period accuracy for historical settings
- [ ] Reference location images properly integrated
- [ ] Color palette matches genre and scene mood
- [ ] Background activity present and appropriate
- [ ] Damage/changes persist across shots

### 6. Audio Design Audit
- [ ] Dialogue language specified and matches characters/setting
- [ ] Dialogue delivery direction included (tone, volume, emotion)
- [ ] Sound effects match visible on-screen events
- [ ] Ambient sound specified for every scene
- [ ] Music direction clear (specific instruments/mood OR "no music")
- [ ] No sound effects playing before their visual trigger
- [ ] Dialogue count within Seedance capacity (15-25 English words / 40-50 Chinese characters per 30s)
- [ ] Mixing priority: dialogue > SFX > music

### 7. Prompt Technical Audit
- [ ] Header block includes duration, style, genre, shot structure
- [ ] Cast block includes all named characters
- [ ] Environment block includes all locations
- [ ] Shot-by-shot script has timecodes and camera direction
- [ ] Camera direction block present
- [ ] Audio direction block present
- [ ] Quality tags present
- [ ] Negative prompt block present
- [ ] No TVC language (packshot, endboard, USP, brand closure)
- [ ] No Vlog language (selfie, smartphone, creator, UGC)
- [ ] No internal analysis or strategy in the prompt body
- [ ] Prompt is structured for Seedance compatibility

### 8. Genre-Specific Checks

#### Action/Thriller
- [ ] Spatial clarity maintained in chase/fight sequences
- [ ] Escalation: each beat raises stakes
- [ ] Obstacle interactions fully specified (approach, contact, execution, landing)
- [ ] Pursuers navigate obstacles differently from each other

#### Fantasy/Sci-Fi
- [ ] Creature physics: weight, inertia, muscle movement specified
- [ ] Scale established with human-scale reference objects
- [ ] Magic/transformation has visible cause-and-effect
- [ ] "No CGI sheen" or equivalent texture requirement included

#### Animated Comedy
- [ ] Comedy timing: setup → beat → punchline → reaction
- [ ] Physical comedy has clear cause-and-effect
- [ ] Character count stable (no appearing/disappearing characters)
- [ ] No licensed characters, celebrity faces, or public figures

#### Romance
- [ ] Physical contact built up to (not sudden)
- [ ] Micro-expressions specified, not just actions
- [ ] Age-appropriate content and appearance
- [ ] No forced contact or non-consensual interaction

#### Historical/Biographical
- [ ] Period-accurate costumes, architecture, props
- [ ] Aging transitions are physically motivated
- [ ] One-take rules followed if continuous shot declared
- [ ] Historical figures depicted respectfully and accurately

#### Continuous One-Take
- [ ] No cuts, fades, dissolves, or montage effects anywhere
- [ ] All transitions happen physically during camera movement
- [ ] Character changes during obscured moments
- [ ] Camera movement is continuous and motivated
- [ ] Spatial logic is maintained throughout

## Common Rejection Triggers

Top failures that make generated short films fail:
1. Character identity drift between shots
2. Physics violations (floating, teleporting, impossible movements)
3. Temporal inconsistency (time going backward, weather changing)
4. Missing completion states (actions without endings)
5. Spatial discontinuity (characters jumping positions)
6. Audio-visual mismatch (sounds without visible causes)
7. Genre contamination (TVC elements in film, Vlog style in cinema)
8. Empty environments (no background activity)
9. Excessive dialogue beyond Seedance capacity
10. Missing negative prompts leading to artifacts

## Post-Generation Review

When user returns with generated video:
1. Frame-by-frame check for character consistency
2. Verify physics: gravity, momentum, contact are realistic
3. Check spatial continuity across shots
4. Verify dialogue lip-sync matches specified language
5. Check environment consistency within scenes
6. Identify any shots where quality drops
7. Output: preserved items, single correction layer, retry prompt
