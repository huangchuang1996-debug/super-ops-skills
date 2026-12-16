# Casting and Beauty Direction

## Define Brand Temperament First

Characters are not neutral assets. First, translate the brand temperament into visible signals:

- `Age perception`: The age range perceived by the audience, not just the biological age;
- `Energy`: Awake, relaxed, sharp, intimate, active, rational, or calm;
- `Era feel`: Contemporary minimalist, futuristic tech, classic luxury, lifestyle documentary, etc.;
- `Proximity`: Celebrity feel, editorial feel, real consumer feel, or professional feel;
- `Market context`: Region, language, and cultural aesthetics, but do not infer appearance based on stereotypes.

If the user does not provide this, propose a clear recommendation and mark it as adjustable. Do not default to assuming that anti-aging products must use more mature, dignified, and conservative female figures.

## Lock in Casting

Specify at least:

1. Gender presentation and cultural background;
2. Target visual age perception, e.g., "27–32 years old feel", rather than just "around 30 years old";
3. Face and skin direction: Natural texture, health status, makeup feel, and glow, without promising efficacy;
4. Hairstyle: Length, structure, volume, parting, and sense of motion;
5. Wardrobe: Silhouette, material, color, and whether it looks like loungewear/professional wear/formal wear;
6. Performance energy: Eye contact, breathing, movement speed, micro-expressions, and posture;
7. Cross-shot consistency: Face, hairstyle, wardrobe, hands, and age perception do not drift.

For group shots of three or more people, do not just copy the same aesthetic template. Read [ensemble-continuity.md](ensemble-continuity.md), establish differences in face shape, hairstyle, wardrobe silhouette, brightness, and posture for adjacent characters, and lock in the exact headcount and seating order.

"Young, beautiful, premium, exquisite" must not be used as the sole casting instructions. These words easily cause the model to revert to generic beauty templates.

## Avoid Unintentionally Generating Traditional Maturity

When the goal is contemporary, light, urban, and lively, avoid stacking the following at the same time:

- Dark silk nightgowns or conservative suits;
- Heavy long curly hair, flat middle parts, or overly styled hair;
- Eyes closed throughout, slow pressing, sitting rigidly, expressionless;
- Warm yellow desk lamps, wood veneer, classic vanity mirrors, and completely dead-center symmetrical composition;
- Low-illuminance side lighting, deep eye socket shadows, and overly warm skin tones;
- Repeatedly emphasizing "mature, classic, elegant, anti-aging".

Do not use age-derogatory expressions in negative prompts. Instead, positively define the target casting and exclude combinations of styling, performance, and lighting that cause the wrong tone.

## Contemporary High-End Beauty Direction

Select according to the brand brief, do not apply mechanically:

- Clear visual age perception that is relevant to the target audience;
- Modern sleek hairstyles or natural, lightweight hair movement;
- Low-saturation neutral colors, clean cuts, and modern wardrobe that is not traditional nightgowns;
- Clear and light makeup, natural skin texture, and distinct eye highlights;
- Movements should be short, precise, and purposeful; avoid ritualistic slowing down;
- Asymmetrical composition, glass/metal/modern urban materials;
- Neutral soft lighting with warm/cool separation, using amber as a product emphasis rather than tinting the entire face warm.

## Beauty Lighting

- Use soft frontal key lighting and slight top rim lighting, preserving eye highlights;
- Control low-angle warm light and harsh side lighting to avoid unintentionally deepening textures under the eyes, nasolabial folds, and hands;
- Use natural perspective mid-to-long focal lengths for close-up shots, avoiding overly wide-angle lens distortion on the face;
- Retain realistic skin texture, do not airbrush into plastic, nor overly emphasize lines;
- Keep facial skin tones neutral, using amber gold only as local reflections and product color.

## Generated Output Review

Diagnose by layer when the user returns the generated output:

1. `Casting`: Visual age perception, face shape, and brand proximity;
2. `Styling`: Whether the hairstyle, makeup, and wardrobe collectively point to the wrong era or demographic;
3. `Performance`: Whether it is too slow, too solemn, continuously eyes closed, or lacking awake energy;
4. `Art Direction`: Whether the space looks like a traditional bedroom, hotel, or old-fashioned vanity;
5. `Lighting / Camera`: Whether a mature feel is magnified due to warm yellow low-illuminance, dead-center composition, or focal length.

First list the successful layers that should be retained, then select the one primary modification layer with the highest impact. When retrying, explicitly state "the rest of the full-video structure remains unchanged" to avoid the model inadvertently ruining the product, shots, and sound.
