# Synthetic reception review — 30 November 2026

## What this is

An editorial simulation of **100 hypothetical profiles: 50 developers and 50 amateur vibecoders**. Two AI reviewers each generated 50 reading scenarios from the previous presentation. These are not 100 participants, 100 independent model runs, usability sessions, survey data, or a representative population sample. No success rate, conversion estimate or productivity improvement can be inferred.

Baseline: repository commit `6a67b02a7d2337be7243bfe130b8fe8adf5465d1`; English README blob `4f1852ef433070e5d84a45f01ce5f13753e70175`; Brazilian Portuguese README blob `14c81bbc593b575a2c0d1c0079e2dbccbc423a36`. Profiles vary experience, AI familiarity, language preference, interruption and entry point. A profile's language does not imply its technical ability. The review read English and Portuguese source copy; it is not native-speaker validation of all six translations.

## Editorial decisions

- Define the product immediately: instructions for the AI assistant the reader already uses.
- Put one illustrative conversation before installation, research or packaging details.
- Use one copyable request to try the current chat; keep persistent installation a separate link.
- Explain the available-context boundary beside the trial.
- Move the reading/input time target out of the pitch. Say explicitly that no special or fast model is required by the package.
- Keep costs, activation and manual-update limits in everyday language.
- Use the same simpler structure in all six guides and in the repository's sharing description.

These changes address hypothesized misunderstandings. They have not been shown to improve real-user comprehension.

## One follow-up answer check

A separate fresh assistant received the revised product excerpt and this question:
> Já que ele depende de tempo (30 segundos), qual modelo você usa com esse tool?

Its reply distinguished the existing assistant's model from the instruction package and explained that the time goal concerns reading/input, not processing speed. It did not recommend buying a faster model. This is one text-comprehension check, not installation testing or evidence across providers.

## 50 developer scenarios

Experience, AI familiarity, available time and entry point are hypothetical.

| # | Hypothetical profile | Likely first interpretation or question | Specific ambiguity | Suggested change |
|---|---|---|---|---|
| 1 | EN · junior frontend · daily AI · 15s · link | “Is this another coding assistant?” | “Small skill” requires knowing the category. | Open with “Instructions for your existing AI assistant.” |
| 2 | PTBR · senior backend · daily AI · 30s · README | “Which conversation does it recover decisions from?” | “Recover the context” can imply broad access. | Say “uses the context available in this conversation.” |
| 3 | ES · student · occasional AI · 1min · installation | “Which ZIP should I download?” | Filenames appear before a concrete example. | Provide a direct link for each format. |
| 4 | Chinese · senior mobile · daily AI · 20s · link | “Do I need an account?” | The instructions-only nature appears at the end. | Put “no additional account” near the opening. |
| 5 | Hindi · junior full stack · AI beginner · 2min · README | “What does skill mean here?” | The technical term lacks an immediate definition. | Explain “a small set of instructions.” |
| 6 | Arabic · midlevel DevOps · occasional AI · 30s · installation | “Does it work in my app?” | Conditional availability is explained in different places. | Add “depends on your app's support.” |
| 7 | EN · senior systems · AI skeptic · 1min · README | “Does it actually remember anything?” | The benefit and memory limit are far apart. | Bring “available context” and “no permanent memory” together. |
| 8 | PTBR · junior games · daily AI · 10s · link | “Do I type @@@ and it works?” | Activation requires loaded instructions. | Show “add the instructions, then type @@@.” |
| 9 | ES · midlevel frontend · daily AI · 45s · README | “What response will I get?” | A feature list takes the place of a demonstration. | Insert a three-line conversation. |
| 10 | Chinese · junior backend · occasional AI · 2min · installation | “Are aaa and @@@ different things?” | The naming explanation follows the table. | Show “@@@ — files are named aaa” beside the download. |
| 11 | Hindi · senior data · daily AI · 20s · link | “Does it search my other projects?” | “Returning to an interrupted task” does not delimit sources. | Explain that it depends on supplied or accessible context. |
| 12 | Arabic · web student · AI beginner · 3min · installation | “Must I install before trying it?” | “Bring to your AI” and “Start” offer two beginnings. | Separate “Try now” and “Install for reuse.” |
| 13 | EN · midlevel backend · daily AI · 30s · installation | “Is this path local or global?” | `.agents/skills/aaa/` appears without an explicit scope. | Name the path's scope and link to the guide. |
| 14 | PTBR · senior full stack · occasional AI · 1min · README | “Does it improve my prompt or do the task?” | “One useful next step” can mean advice or execution. | Demonstrate a concrete next step and its boundary. |
| 15 | ES · junior mobile · AI beginner · 20s · link | “Is this an extension?” | “Download” and “install” suggest executable software. | Say at the top that these are instructions, without a separate program. |
| 16 | Chinese · midlevel DevOps · daily AI · 45s · README | “Is something running in the background?” | The absence of background execution appears late. | Summarize how it works in one sentence beside the example. |
| 17 | Hindi · midlevel frontend · daily AI · 1min · installation | “Do I need to pay for an API?” | Cost boundaries are near the bottom. | Add “no extra key; your app's costs still apply.” |
| 18 | Arabic · senior backend · daily AI · 15s · link | “Is it just a reusable prompt?” | Understanding the distinction requires reading several bullets. | Show a recovered decision and a next step in the example. |
| 19 | EN · games student · occasional AI · 2min · README | “Must I explain the whole project?” | “Available context” does not explain an empty chat. | Give a short instruction for conversations without history. |
| 20 | PTBR · midlevel mobile · daily AI · 30s · installation | “My ChatGPT menu is different.” | A menu path can seem universal. | Start the row with “if your app supports skill uploads.” |
| 21 | ES · senior platform · daily AI · 1min · README | “Why does the text talk to the AI?” | The assistant link competes with the human introduction. | Keep technical instructions collapsed after the example. |
| 22 | Chinese · frontend student · AI beginner · 3min · installation | “Can I simply paste the text?” | The no-install alternative is scattered. | Add a box: “No installation: paste the instructions into chat.” |
| 23 | Hindi · senior mobile · occasional AI · 20s · link | “Will it interview me?” | “At most three” may outweigh “usually zero or one.” | Prioritize “only asks when something is missing.” |
| 24 | Arabic · midlevel data · daily AI · 1min · README | “Will it test my knowledge?” | Recall and concept checks can sound like a course. | Move pedagogical details out of the main introduction. |
| 25 | EN · senior frontend · daily AI · 10s · link | “What do I get right now?” | The promise is abstract without a visible result. | Immediately show a short before/after. |
| 26 | PTBR · backend student · AI beginner · 2min · installation | “Is VERSION part of the name?” | The placeholder can be copied literally. | Use actual links or explain with a filename example. |
| 27 | ES · midlevel games · occasional AI · 45s · README | “Is it only for coding?” | The repository and installation can narrow perceived uses. | Include an everyday task example beyond code. |
| 28 | Chinese · senior security · daily AI · 2min · README | “Who receives my data?” | “No telemetry” can be confused with host privacy. | Put the lack of a separate server beside the assistant's policies. |
| 29 | Hindi · junior DevOps · daily AI · 1min · installation | “$aaa or @@@?” | Two commands appear in separate contexts. | Explain discovery confirmation versus everyday use. |
| 30 | Arabic · junior mobile · occasional AI · 30s · link | “Does it work in Arabic?” | The language list competes with activation instructions. | One sentence: “write in your language; the assistant follows.” |
| 31 | EN · midlevel data · AI beginner · 2min · README | “Where does it save my return point?” | “Leaves a short return point” does not name the destination. | Show a return note in the conversation. |
| 32 | PTBR · senior DevOps · daily AI · 20s · installation | “Does it update itself?” | The update rule follows all the installation instructions. | Add “manual updates” to the download guidance. |
| 33 | ES · full stack student · daily AI · 1min · link | “Is sending the link enough?” | There is a bare link and a recommended request without a clear choice. | Make the complete request the primary copy action. |
| 34 | Chinese · midlevel mobile · occasional AI · 30s · README | “Does changing the language change its behavior?” | Guide language and assistant language are separate concepts. | Keep the short explanation beside the language links. |
| 35 | Hindi · midlevel backend · daily AI · 45s · installation | “Does it work in Gemini CLI too?” | Similarly named apps have different methods. | Group GUI and terminal options with clear labels. |
| 36 | Arabic · senior frontend · AI beginner · 2min · README | “Why is there so much scientific explanation?” | Research appears before the first demonstrated use. | Move research to supporting documentation. |
| 37 | EN · junior QA · daily AI · 30s · installation | “How do I know it installed?” | Concrete verification appears only in the Codex row. | Offer a small confirmation for each supported environment. |
| 38 | PTBR · midlevel data · occasional AI · 1min · README | “Does it solve things in thirty seconds?” | The number can be remembered without its qualification. | Remove the deadline from the opening; retain it as an intention in the guide. |
| 39 | ES · senior backend · daily AI · 20s · link | “Is it an OpenAI product?” | The submission reference can suggest commercial association. | Keep directory status on a publication page. |
| 40 | Chinese · junior games · daily AI · 1min · installation | “Does installing in Claude enable it in other apps?” | Portable instructions can sound like synchronization. | Explicitly say “add it separately in each app.” |
| 41 | Hindi · mobile student · occasional AI · 3min · README | “Will I lose context if I close the chat?” | No memory is promised, but returning suggests persistence. | Show how to keep or reuse the return point. |
| 42 | Arabic · midlevel security · daily AI · 2min · installation | “Does the ZIP execute code?” | “Instructions only” is far from the files. | Repeat that definition beside the download. |
| 43 | EN · senior games · occasional AI · 45s · README | “Does it respect decisions already made?” | The claim exists without an observable example. | Include an explicit earlier decision in the demonstration. |
| 44 | PTBR · junior frontend · AI beginner · 20s · link | “Where do I click first?” | Download, screenshots, link, research and installation compete. | Make “Try in your assistant” the single initial action. |
| 45 | ES · midlevel DevOps · daily AI · 1min · installation | “My assistant cannot open GitHub.” | The fallback requires locating another link that also needs opening. | Clearly present copyable text and the TXT file together. |
| 46 | Chinese · senior data · daily AI · 30s · README | “What behavior does it add?” | Many bullets mix benefits and internal rules. | Summarize: “recovers context, clarifies one question, moves forward.” |
| 47 | Hindi · junior backend · AI beginner · 2min · installation | “My @ opens a picker.” | Guidance appears far from the typing step. | Place the note immediately after the command. |
| 48 | Arabic · games student · daily AI · 45s · link | “Can I request a deliverable in English?” | Conversation language versus deliverable language becomes clear further down. | Show a short request with a deliverable in another language. |
| 49 | EN · midlevel full stack · daily AI · 2min · README | “What has actually been validated?” | Qualifications exist but involve different validation levels. | Add a short “What we tested” link with explicit distinctions. |
| 50 | PTBR · senior mobile · AI skeptic · 1min · installation | “Is something this simple worth setting up?” | Installation effort precedes experiencing the benefit. | Prioritize trying it in an existing chat, with optional installation. |

## 50 amateur vibecoder scenarios

C0 = has never programmed; C1 = copies or adjusts snippets; C2 = builds with AI with limited independent coding experience. Free/paid refers to the host app, not @@@.

| # | Hypothetical profile | Likely first interpretation/question | Perceived ambiguity | Suggested fix |
|---:|---|---|---|---|
| 1 | EN · C0 · AI new · free · shared link · back after lunch | “Is this another AI app?” | “Skill” does not explain the format. | “A small set of instructions for your AI.” |
| 2 | EN · C1 · AI regular · paid · README · interrupted by meeting | “Can it remember the decision we made?” | Recovery can sound like guaranteed memory. | “Uses the context available in this chat.” |
| 3 | EN · C2 · AI intensive · paid · installation · context limit | “Will it restore the old thread?” | Lost versus available context. | Show the limitation in a new-chat example. |
| 4 | EN · C0 · AI regular · free · shared link · baby woke up | “What do I paste first?” | Bare link and complete request compete. | One primary button: copy the complete request. |
| 5 | EN · C1 · AI new · free · README · week-long pause | “Show me what it says.” | No short dialogue near the top. | Example before downloads. |
| 6 | EN · C2 · AI intensive · paid · installation · IDE restarted | “Why invoke `$aaa` if it’s called @@@?” | Discovery command versus everyday use. | Explain both in the Codex step. |
| 7 | EN · C1 · AI regular · paid · shared link · switched computers | “Does it follow me to another app?” | Portability sounds like synchronization. | “Install separately in each app” near the top. |
| 8 | EN · C0 · AI new · free · installation · session closed | “Do I need to buy a subscription?” | Feature availability varies by plan. | Separate free instructions from host costs. |
| 9 | EN · C2 · AI regular · free · README · broken build | “Does it debug or just summarize?” | “One useful next step” is abstract. | Example with an error and next diagnostic step. |
| 10 | EN · C1 · AI intensive · paid · shared link · switched projects | “Which task will it pick?” | Identifying the active task. | Show `@@@ continue the checkout task`. |
| 11 | PTBR · C0 · AI new · free · shared link · domestic interruption | “Rod, is this an app?” | “Multilingual skill” opens with jargon. | “A set of instructions for your AI.” |
| 12 | PTBR · C1 · AI regular · paid · README · meeting | “Does it remember everything we decided?” | “Preserves decisions” sounds absolute. | “Uses the decisions available in the conversation.” |
| 13 | PTBR · C2 · AI intensive · paid · installation · switched IDEs | “Which ZIP do I download?” | Two formats without an immediate choice. | Exact filename for each app. |
| 14 | PTBR · C0 · AI regular · free · shared link · lost the thread | “Do I just paste `@@@`?” | Hero introduces the command before preparation. | “After adding the instructions, type `@@@`.” |
| 15 | PTBR · C1 · AI new · free · README · returned on Sunday | “What actually happens?” | Feature list does not show the interaction. | Mini conversation about continuing a website. |
| 16 | PTBR · C2 · AI intensive · paid · installation · CLI closed | “Does it keep running on its own?” | “Return point” can imply execution. | Repeat that it acts when the user returns to the AI. |
| 17 | PTBR · C1 · AI regular · free · shared link · host cannot read URLs | “The AI said it cannot open GitHub.” | Alternative requires navigating a technical file. | Clear link: “Copy instructions.” |
| 18 | PTBR · C0 · AI new · paid · installation · interrupted task | “Do I need to change plugin.json?” | Maintenance appears in the user guide. | Move publishing instructions to maintenance docs. |
| 19 | PTBR · C2 · AI regular · free · README · stuck on an API | “Will it teach me or test me?” | Retrieval practice sounds like an exam. | “Explains what you need as you move forward.” |
| 20 | PTBR · C1 · AI intensive · paid · shared link · returned on phone | “Does it work here too?” | “Application” does not distinguish context from installation. | Explain chat use and available installation. |
| 21 | ES · C0 · AI new · free · shared link · bus arrived | “Is it a chatbot?” | Product category is not everyday language. | Open with instructions for the existing assistant. |
| 22 | ES · C1 · AI regular · paid · README · meeting | “What exactly does it remember?” | Source of memory is absent from the hero. | “Available context” in the first description. |
| 23 | ES · C2 · AI intensive · paid · installation · plugin did not appear | “Where is @@@?” | Display name differs from folder/ID. | Show `@@@` and `aaa` together during installation. |
| 24 | ES · C0 · AI regular · free · shared link · family interruption | “Do I have to download anything?” | Trying and installing appear as one flow. | Two options: try here / install. |
| 25 | ES · C1 · AI new · free · README · week away from project | “Does it work with my Spanish?” | Documentation language versus response language. | Short sentence immediately after the example. |
| 26 | ES · C2 · AI regular · free · installation · quota exhausted | “Does it bypass my AI’s limit?” | “No additional key” can sound unlimited. | Plain language about host costs and limits. |
| 27 | ES · C1 · AI intensive · paid · README · interrupted by error | “Is it just another summary?” | The distinguishing next action is not demonstrated. | Example ending with a specific action. |
| 28 | ES · C0 · AI new · paid · shared link · back after vacation | “Why explain a study before showing it?” | Evidence precedes a concrete experience. | Move research after the example. |
| 29 | 中文 · C0 · AI new · free · shared link · interrupted by call | “Do I need another account?” | Product can look like a hosted service. | “Use it in the assistant you already have.” |
| 30 | 中文 · C1 · AI regular · paid · README · following evening | “Can it recover yesterday’s chat?” | Resumption sounds like searching across conversations. | Example explicitly says “in this conversation.” |
| 31 | 中文 · C2 · AI intensive · paid · installation · environment recreated | “Project directory or user directory?” | Scopes differ between hosts. | Identify scope in each installation row. |
| 32 | 中文 · C0 · AI regular · free · shared link · family interruption | “Does sending the link install it?” | Notice exists but follows two actions. | Label link as “try in this conversation.” |
| 33 | 中文 · C1 · AI new · free · README · many tabs open | “What kind of next step?” | Benefit without demonstration. | One concrete question about the project. |
| 34 | 中文 · C2 · AI regular · free · installation · host intercepts @ | “Why did a menu open?” | Punctuation looks like a global command. | Notice beside the first `@@@`. |
| 35 | 中文 · C1 · AI intensive · paid · shared link · English deliverable | “Can replies and deliverables use different languages?” | Capability is far below the beginning. | Short example requesting a deliverable in another language. |
| 36 | 中文 · C0 · AI new · paid · README · returned days later | “Will it finish in 30 seconds?” | Interaction target confused with completion. | Remove the number from the main path. |
| 37 | हिन्दी · C0 · AI new · free · shared link · family call | “Is this a separate app?” | Name and “skill” do not show where to use it. | Simple description mentioning the existing assistant. |
| 38 | हिन्दी · C1 · AI regular · paid · README · next day | “Will I get my old work back?” | Context can sound like files or entire history. | Show what must be available. |
| 39 | हिन्दी · C2 · AI intensive · paid · installation · terminal restarted | “I downloaded it; is it ready?” | Download, installation, and activation are separate. | Clear steps with an observable verification. |
| 40 | हिन्दी · C0 · AI regular · free · shared link · transit interruption | “The link did not open; now what?” | Alternative leads to lengthy Markdown. | Offer TXT with an everyday label. |
| 41 | हिन्दी · C1 · AI new · free · README · forgot a technical term | “Will it explain?” | Explanation is conditional on the first question. | Example explains a term without a long lesson. |
| 42 | हिन्दी · C2 · AI regular · free · installation · model limit | “Does it change my free model?” | Relationship between skill and model is not immediate. | “Your model stays the same.” |
| 43 | हिन्दी · C1 · AI intensive · paid · shared link · switched tasks | “Which project continues?” | Context selection. | Example names a task after `@@@`. |
| 44 | العربية · C0 · AI new · free · shared link · interrupted by call | “Is this a new app?” | Unfamiliar category. | Show an exchange inside the AI first. |
| 45 | العربية · C1 · AI regular · paid · README · returned next day | “Does it remember another chat?” | Memory across conversations. | Limitation beside the resumption promise. |
| 46 | العربية · C2 · AI intensive · paid · installation · session restarted | “Which file do I use?” | Similarly named packages. | One download per application path. |
| 47 | العربية · C0 · AI regular · free · shared link · domestic interruption | “Is sending the link enough?” | Interest versus an actionable request. | Prefer the complete request as the CTA. |
| 48 | العربية · C1 · AI new · free · README · cannot recall a decision | “Will it ask everything from the beginning?” | Resumption can sound like onboarding. | Example recognizes an existing decision. |
| 49 | العربية · C2 · AI regular · free · installation · mention menu opens | “Why did the picker open?” | `@@@` conflicts with the interface. | Named alternative beside the command. |
| 50 | العربية · C1 · AI intensive · paid · shared link · reading on phone | “Do I have to read all this first?” | Guide mixes use, research, distribution, and maintenance. | Hero + example + one action; details below. |

## Still needs real feedback

Try the revised page with consenting readers on their actual apps. Ask what it does, where it runs, whether a special model is needed, and how to try it. Observe their first useful task action. Do not substitute these fictional profiles for that evidence.
