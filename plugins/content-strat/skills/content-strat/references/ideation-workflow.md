# Content ideation workflow (Job 2)

Research and strategy only, with no drafting. The output is a prioritized list of content ideas, each one backed by data, competitor context, and buyer insight, with an angle, ready to hand to craft.

Moved here from craft when content-strat became its own plugin. craft's Full workflow still runs the complete drafting process; ideation now starts here.

---

## Intake

If a strategy context file is loaded, most of this is already answered: take the pillars, triggers, committee roles, and competitors from it and ask only what's missing. Otherwise, ask in one AskUserQuestion round:

1. **Goal:** pipeline in a segment, organic and AI-answer visibility, thought leadership and category, product education, competitive positioning, or sales enablement.
2. **Scope:** a single topic in depth, a quarter's calendar, a specific gap, a brainstorm around a theme, or a tentpole.
3. **Who and when:** which buying-committee role and buying stage to focus on, and any trigger to build around.
4. **Constraints:** keywords already chosen, competitors to watch, formats the team can produce, and a timeline.

## Trend scan

Before the research pass, run WebSearch on recent coverage of the company's market. If the strategy file doesn't name the beat and the publications its buyers read, ask. A good B2B default: the two or three trade publications for the industry, one or two general business and tech outlets, the analyst firms that cover the category, the practitioner communities the ICP uses (subreddits, Slack groups, Hacker News for technical buyers), and the newsletters and podcasts the committee follows.

Condense the results into **five trending topics**. For each one, give:
- **Topic:** a one-line description.
- **Why now:** the news, regulation, launch, or debate driving it.
- **Sources:** which publications covered it, with links where possible.
- **Angle for us:** how it connects to a pillar, a trigger, or the point of view, and what we could credibly say that others aren't.

Show the five to the user before continuing. They're context for the conversation, not commitments. The user may build on one, ignore them all, or use them as background for something else.

## Mine the buyer

Before keyword data, go to the buyer's own words, using `voc-message-mining.md`: sales call notes, support tickets, reviews, community threads, and won and lost deal notes. Pull the questions buyers ask, the objections that stall deals, the triggers that started them looking, and what they compare you against, including doing nothing. Each recurring question or objection is a candidate idea with its evidence built in.

If sales or customer success can be asked directly, ask: "What do you wish you had a piece of content for?" It's the fastest ideation question in B2B.

## Research pass

Run a focused SEO and GEO pass so the ideas rest on evidence, and weave the findings into the conversation rather than dumping a report. Without data tools, that means the trend scan, the buyer mining, and whatever keywords, queries, or performance numbers the user can share. If the insights plugin is installed and wired, its `seo-geo` skill supplies the tool sequence and the site's real numbers, and `aeo-insights` supplies AI-answer visibility. Delegate there instead of repeating that here.

The useful order: keyword and SERP research, then competitor and gap analysis (a content audit from `content-audit.md`, if one exists, already holds the gap list), then topic clustering against the pillars, then the site's own traffic numbers where they sharpen the angle.

Run only the steps whose data source is connected. For anything else, ask the user for the data rather than inventing volumes, difficulty, rankings, or AI-citation figures. The trend scan, the buyer mining, and the strategy steps work with no data source at all.

## Schwartz pass on each idea

After research and before the final list, run each strong idea through a quick Schwartz diagnosis. This shows how the piece should open, not only what it covers.

For each top idea, answer:
1. **Reader awareness:** where the target reader stands (unaware through most aware).
2. **Market sophistication:** how crowded the conversation is (stages 1 to 5).
3. **Messaging implication:** what the headline and lead need to do at that intersection. For example, "problem-aware and stage 3 means lead with the mechanism, not the promise."

Work this into each idea as one or two sentences. Don't build a table. The idea description should tell the user how to write the piece, not only what to write. The model is in `schwartz-copywriting.md` and the grid is in `schwartz-5x5-matrix.md`. Flag unusual intersections, such as unaware and stage 5, because those need longer copy and a different approach. For ideas that ask the reader to switch or adopt, add the Four Forces check from `jtbd-four-forces.md`: which anxiety or habit does the piece have to defuse?

## Score

Score every idea with the B2B prioritization model in `pillars-and-planning.md`: buyer impact, strategic fit, the jobs it does, right to win, and effort.

## Output

A prioritized list in three groups: quick wins, strategic bets, and long tail. For each idea:
- **Working title and target keyword(s)**, with volume and difficulty if a data source supplied them
- **Pillar, buying stage, committee role,** and **trigger** (if any)
- **Content type:** guide, comparison page, research report, tool, customer story, webinar, and so on
- **Messaging angle:** the Schwartz-informed direction for the headline and lead, in one or two sentences
- **Why this one:** the evidence (a buyer question, an objection, a data point, a gap)
- **Jobs it does:** ranks, gets cited by AI, arms the champion, enables sales, earns links, feeds social and email
- **AI citation opportunity:** grounded in an aeo-insights pull, with its window stated. If that isn't available, mark it "not grounded" rather than guessing.
- **Effort:** light, medium, or heavy
- **Score**

## Handoff

After the user picks, offer two paths: "Want these on the calendar first, or ready to draft one now?"

- **Plan:** run Job 3 from `pillars-and-planning.md` and write briefs for the picks.
- **Draft:** hand to craft with a brief (pillar, stage, committee role, trigger, the content gap sentence, the Schwartz angle). craft runs the content type's standard path (Full, Medium, Light, or Template) and confirms the promise from the brief in one round instead of asking fresh. The Schwartz pass carries forward, so don't repeat it unless the audience changes. Blogs go through craft to the blog skill, whose brief workflow can take the content-strat brief as its starting point.
