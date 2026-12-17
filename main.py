import os

# Save the burnt rice: exactly three short steps.
#
# Craft notes, from the chef-assistant skill:
# - Judge order: practical right away, texture preserved,
#   burnt smell cut, charred bits kept out of the saved rice.
# - Step one stops the damage: off the heat and into cold
#   water, because the pot keeps scorching long after the
#   stove is off and every second spreads the burnt taste.
# - Step two protects texture: lift only the top layer with
#   a flat spoon, never stir or scrape, so grains stay
#   separate instead of turning to smoky mush.
# - Step three is the classic smell trick: a slice of white
#   bread laid on top absorbs the burnt aroma while the
#   lid traps steam and finishes the grains gently.
# - Exactly three numbered steps, plain English, nothing
#   a home cook needs to buy or look up first.

STEPS = (
    "1. Take the pot off the heat at once and set its base in "
    "cold water to stop the scorching. "
    "2. Without stirring or scraping, lift only the clean top "
    "layer of rice into a fresh bowl with a flat spoon. "
    "3. Lay a slice of white bread on the saved rice, cover "
    "for 5 minutes to absorb the burnt smell, then discard "
    "the bread and fluff gently."
)



# Revision: bread trick stays as step three, no stirring.
# Second pass: exactly three steps, texture protected.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STEPS)


main()
