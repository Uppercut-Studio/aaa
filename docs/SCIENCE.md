# Why this design might help

@@@ is **research-informed, not research-validated**. The intended benefit is less effort reconstructing a task after an interruption: recover decisions, identify the next action and leave a useful return point. That is a design hypothesis. We have not run a controlled user study of this skill, measured quality-of-life improvement or established benefits for people with ADHD or parents of young children.

## Evidence and the design choices it informs

| Research | What was found | How @@@ applies the idea — an inference, not a tested product effect |
| --- | --- | --- |
| Mark, Gudith & Klocke (2008), 48 participants [1] | Interrupted email tasks were completed faster, with no significant difference in errors, but with more reported stress, frustration, time pressure and effort. Faster completion alone did not mean a better experience. | Keep orientation short and avoid adding a demanding questionnaire. Evaluate effort and accuracy as well as speed. |
| Leroy & Glomb (2018), four studies [2] | Brief plans for returning to interrupted work reduced attention residue—continued thoughts about the previous task—and protected performance on the interrupting task under the studied conditions. | Leave a concrete return point. The study did not establish faster resumption of the original task or an effect of an AI-written summary. |
| Gollwitzer & Sheeran (2006), meta-analysis of 94 independent tests [3] | If–then plans linking a situation to an action improved goal attainment on average, with standardized effect size d = 0.65. This is not a 65% improvement and not an estimate for this skill. | Make the next action concrete and easy to connect to returning. A short next-step suggestion is not equivalent to the full interventions studied. |
| Karpicke & Blunt (2011), two experiments [4] | Practicing recall of science material improved later conceptual learning compared with elaborative study using concept maps, including inference questions. | Occasionally apply an already explained concept in a real project decision. This is different from the study protocol; recognition of a suggested option may require less recall. Skip checks when execution matters more. |

## What the research does not establish

The **three-question ceiling**, **one-question-at-a-time interface**, inline term definitions and **30-second reading/input target** are product choices. These papers do not validate those exact thresholds or the combination implemented here. Thirty seconds is neither a guaranteed model response time nor an established human resumption time. No universal “minutes saved per interruption” claim is made.

Assistant mistakes, missing context, bad suggestions and setup friction can erase any benefit. Do not present an AI-generated recap as verified task history. Research on workers or students does not by itself establish a treatment, parenting benefit or improvement in everyday life for every user.

## How to test whether it helps

No user-outcome data has been collected by this project. A useful future evaluation would compare ordinary assistant use against @@@ on comparable interrupted tasks, randomize the order, and report the sample, model, language, task difficulty and failed attempts. Measure time to the first **correct useful action**, repeated questions, preserved decisions, errors and perceived effort. Record tool latency separately from reading/input effort. Study sustained use before making quality-of-life claims.

Any real participant study would need an explicit consent and privacy process. The current skill adds no telemetry. Existing synthetic behavior and packaging checks are documented in [REVIEW.md](../REVIEW.md); they are not evidence of real-user benefit.

## Sources

1. Mark, G., Gudith, D., & Klocke, U. (2008). *The Cost of Interrupted Work: More Speed and Stress*. CHI. [Author-hosted paper](https://ics.uci.edu/~gmark/chi08-mark.pdf). DOI: [10.1145/1357054.1357072](https://doi.org/10.1145/1357054.1357072).
2. Leroy, S., & Glomb, T. M. (2018). *Tasks Interrupted: How Anticipating Time Pressure on Resumption of an Interrupted Task Causes Attention Residue and Low Performance on Interrupting Tasks and How a “Ready-to-Resume” Plan Mitigates the Effects*. Organization Science, 29(3), 380–397. [Publisher](https://pubsonline.informs.org/doi/10.1287/orsc.2017.1184). [University account clarifying what was not tested](https://www.washington.edu/news/2018/01/16/task-interrupted-a-plan-for-returning-helps-you-move-on/).
3. Gollwitzer, P. M., & Sheeran, P. (2006). *Implementation Intentions and Goal Achievement: A Meta-Analysis of Effects and Processes*. Advances in Experimental Social Psychology, 38, 69–119. DOI: [10.1016/S0065-2601(06)38002-1](https://doi.org/10.1016/S0065-2601%2806%2938002-1). [Paper copy](https://www.decisionskills.com/uploads/5/1/6/0/5160560/2006_gollwitzersheeran_implementation_intentions.pdf).
4. Karpicke, J. D., & Blunt, J. R. (2011). *Retrieval Practice Produces More Learning than Elaborative Studying with Concept Mapping*. Science, 331, 772–775. DOI: [10.1126/science.1199327](https://doi.org/10.1126/science.1199327). [Author-hosted paper](https://learninglab.psych.purdue.edu/downloads/2011/2011_Karpicke_Blunt_Science.pdf).

Sources checked 29 November 2026. Papers are linked, not redistributed under this repository's MIT license.
