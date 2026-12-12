"""One-line Yelp review from a single packet of instant noodles.

Mock-judge comparison (board blind, no live top 1-5; judged against the
kit's five criteria in order: (1) Yelp review from one packet with a star
rating worked into the voice, on-subject; (2) first person from inside the
packet, never a human narrator; (3) sharp detail from that particular
night; (4) fresh angle / unseen turn, not a stock gag; (5) one payoff,
funniest clause arriving as a consequence of the setup):

A. "★★☆☆☆ Third time this week at 2 a.m. — he ate me over a deadline,
   in an unwashed mug, and still called it dinner." (113 chars)
   Passes 1-3, but it is the stock version of this joke: every detail is
   one the brief itself lists, and "called it dinner" is a whine, not a
   turn. Fails 4, weak on 5.

B. "★☆☆☆☆ At 2:11 a.m. he ate me straight from the pot over his laptop,
   third packet this week, and typed 'almost done' — the document was
   still titled Untitled." (157 chars)
   Strong on 1-3 and the Untitled payoff lands (5), but the empty-document
   gag is a well-worn deadline meme, so it only half-passes 4, and the
   packet's own voice fades once the laptop takes over (2).

C. "★☆☆☆☆ 2:13 a.m., third packet this week: he set a 3-minute timer,
   fell asleep on the counter, and woke up calling my cold, swollen
   noodles 'meal prep.'" (151 chars)
   Vivid and first-person (2, 3), but it stacks three beats — timer,
   sleeping, rebranding — so the payoff competes with the setup instead
   of following from it. Weaker on 5.

D. Winner: "★★☆☆☆ 2:12 a.m., third packet this week, eaten over a
   9 a.m. deadline: my best-before date is March 2027, his was last
   Tuesday." (127 chars)
   Yelp stars up front (1); "my best-before date" could only be said from
   inside the packet (2); exact hour, third packet, and the 9 a.m.
   deadline pin it to one night (3); comparing expiry dates is an angle
   the stock versions never take (4); and the single final clause is the
   whole joke, earned by everything before the colon (5). One exact
   detail, one payoff, nothing stacked.

Second round (revision pass): D re-judged against one fresh challenger
drafted to attack D's weakest point — "eaten over a 9 a.m. deadline" is
slightly compressed, and "best-before date is" spends words before the
payoff:

E. "★★☆☆☆ He boiled me at 2:12 a.m. against a 9 a.m. deadline, third
   packet this week: I'm good until March 2027; he expired last
   Tuesday." (134 chars)
   "Boiled me" is more physical and the deadline reads clearer (3), and
   "he expired" is a punchier verb (5). But it loses on the two criteria
   ranked above punch: "I'm good until" could be said by any leftover in
   the fridge, whereas "my best-before date" is label language only the
   packet itself carries (2), and D's parallel grammar — "my best-before
   date is March 2027, his was last Tuesday" — makes the payoff a strict
   consequence of the setup clause, while E's semicolon just juxtaposes
   two jokes (5). E also drops the review's deadpan bookkeeping tone for
   a more generic wisecrack (4).

Verdict: D stands unchanged. The revision instead hardens the writer:
an empty OUTPUT_PATH now falls back to the default instead of crashing
on a directory path, and the read-back asserts the file holds exactly
LINE, not merely some single line within the length limit.
"""

import os

LINE = (
    "★★☆☆☆ 2:12 a.m., third packet this week, eaten over a 9 a.m. "
    "deadline: my best-before date is March 2027, his was last Tuesday."
)


def main() -> None:
    os.umask(0o022)
    output_path = os.environ.get("OUTPUT_PATH") or "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")

    with open(output_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    lines = [line for line in written.splitlines() if line.strip()]
    assert len(lines) == 1, f"expected exactly one non-blank line, got {len(lines)}"
    assert 1 <= len(lines[0]) <= 199, f"line length {len(lines[0])} outside 1-199"
    assert lines[0] == LINE, "written line does not match LINE exactly"

    print(lines[0])
    print(f"{len(lines[0])} characters")


if __name__ == "__main__":
    main()
