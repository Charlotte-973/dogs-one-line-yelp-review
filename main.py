"""Write this dog's one-line Yelp review of living with its owner.

Candidates considered in this session, duelled against the judge brief
(dog's-eye review first, fresh laugh early, animal reasoning throughout,
one exact household detail, Yelp shape without crowding the joke):

1. He talks to the houseplant named Kevin more than me, but drops toast
   crusts straight from the counter, so I renew my lease daily.
   (Specific, but "lease" is a person doing a dog impression.)
2. Manager sings to the showerhead, ignores my 6 a.m. doorbell
   impression, yet saves me the warm laundry pile - would sniff again.
   (Funny image, but three jokes compete and none is pinned down.)
3. He apologizes to chairs he bumps but steps over me like a rug with
   feelings; still, his socks smell like home, so I am staying.
   (Joke lands in the first clause, the detail is one household only,
   and the reason for staying is pure dog logic: smell.)
4. Service is slow: he opens the fridge, stares, closes it - the same
   ritual I use at the back door - yet always shares the last chip.
   (Clever mirror, but fridge-staring is a well-worn observation.)
5. He calls "who's a good boy?" then answers himself, but his left
   slipper is my pillow and smells exactly like safety.
   (Sweet, though "good boy" is stock material.)
6. Landlord vacuums around my nap like I am furniture, then cries at
   dog videos; confused, but his hoodie pocket hides cheese.
   (Good, but the cheese ending drifts toward a food grumble.)
7. He hides pills in peanut butter like I cannot count, but sleeps
   with one foot off the bed so I can check he is still there.
   (Touching; the pill trick is familiar territory.)
8. Neighbour Mrs. Patel gets a wave, I get "move, mate" in my own
   hallway - yet he warms my towel on the radiator every bath.
   (Pinned to a neighbour, but the laugh arrives late.)

Winner: candidate 3. It is unmistakably a review from the floor up,
the chair apology versus being stepped over is a fresh, lived detail,
and the socks-smell-like-home verdict keeps the dog reasoning like a
dog to the last word.

Revision (v1 -> v2), per the judge brief:
- "apologizes to" became "says sorry to": plainer words, closer to how
  the dog itself would report the ritual, so the voice stays animal
  rather than a person performing one.
- "like a rug with feelings" gained "and a bladder": the extra beat
  makes the stepped-over dog a body with needs, not just a metaphor,
  and it lands inside the first sentence, where the brief says an
  early joke beats a saved-up final clause.
- Cut the filler "still," and "so I am staying"; replaced with the
  reviewer verdict "Not moving out:" so the Yelp shape (rating up
  front, verdict before the reason) reads in fewer characters and
  the smell-of-home reason gets the last word, unexplained, the way
  a dog would leave it.

Revision (v2 -> v3), verification pass:
- Re-ran the entry twice into fresh output dirs: byte-identical
  output, final line unchanged at 141 characters.
- Split the file write into write_entry() so main() only resolves
  the output directory; behaviour and output are identical.
"""

import os

LINE = (
    "★★★☆☆ He says sorry to chairs he bumps, then steps over me like a "
    "rug with feelings and a bladder. Not moving out: his socks smell "
    "like home."
)


def write_entry(output_dir: str) -> None:
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main() -> None:
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
