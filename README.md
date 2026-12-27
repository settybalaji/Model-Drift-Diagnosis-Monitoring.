# Task 4: Model Drift Diagnosis and Monitoring

> **For your certificate you only need the steps in START-HERE.md.** This file describes the full project. It is optional.

**Field:** AI & Machine Learning · **Level:** Capstone · **Time:** about 34 hours
**Organisation:** Tantuvi Textiles (fictional), a power-loom weaving mill in Ichalkaranji, Maharashtra

## The situation

On 7 September 2026 Tantuvi Textiles switched on **loom-health model v1**. An outside contractor built it. Twice a day, every loom's vibration logger sends ten summary features. v1 labels each reading `normal`, `bearing_wear`, `belt_slip` or `misalignment`. Anything not `normal` appears on the maintenance screen.

For four weeks it went well. Then the complaints started:

- Hall B technicians say the screen "cries wolf" all day.
- The six new looms in Hall C are flagged almost every shift.
- Hall A really is having more belt trouble, and the team wants to know if the model can be trusted there.

The contractor has left. The maintenance head asks you to take ownership of v1. She wants to know:

1. What went wrong, when, and where?
2. Which problems are the model's fault, and which are not?
3. What should be fixed, and is a retrained model better? Prove it.
4. How will we notice the next problem in days, not weeks?

A new week of readings (week 13) has just arrived. Your monitor must run on it.

## What is in the kit

| File | What it is |
| --- | --- |
| `README.md` | This brief. |
| `docs/handover_note_v1.md` | The contractor's handover note. Read it critically. |
| `docs/plant_change_log.md` | Everything the plant office logged from September to December. Not every change matters. |
| `docs/logger_firmware_2.3_release_notes.txt` | The logger vendor's bulletin for firmware 2.3. |
| `model/model_v1.json` | The live model as plain numbers (log transforms, centres, scales, coefficients). |
| `model/score_v1.py` | Scores any CSV with v1. Standard library only. Use it to check the logged predictions. |
| `data/loom_register.csv` | One row per loom: `loom_id`, `hall`, `loom_model`, `nominal_picks_per_min`, `commissioned_on`. |
| `data/reference_window.csv` | The labelled data v1 was trained on. 1 Jun to 30 Aug 2026. Columns: `reading_id`, `timestamp_ist`, `loom_id`, `hall`, `firmware`, the ten features, `label`. |
| `data/production_log.csv` | Live readings, 7 Sep to 29 Nov 2026 (weeks 1 to 12). Columns: `reading_id`, `timestamp`, `loom_id`, `hall`, `firmware`, the ten features, `pred_v1`, `conf_v1`. Straight from the gateway, so not clean. |
| `data/verified_labels.csv` | Audit checks. Each day the maintenance lead picks live readings **at random** and a technician checks the loom. Columns: `reading_id`, `checked_on`, `verified_label`, `technician`. |
| `data/incoming_week13.csv` | The newest week, 30 Nov to 6 Dec 2026. Same columns as the production log. No audit labels yet. |
| `starter/monitor.py` | The contractor's unfinished drift monitor. It has bugs. |
| `starter/test_monitor.py` | Two example tests. Both fail on the contractor's code. |
| `starter/requirements.txt` | Packages for your repository. |
| `starter/github-actions-tests.yml` | A ready workflow that runs your tests on GitHub for free. |

The ten features are explained in the handover note.

## Ground rules

- **Weeks:** week 1 starts on Monday 7 September 2026 at 00:00 **IST**. Each week runs Monday to Sunday, plant time.
- **No peeking:** when you compare models, train only on data up to the end of week 9. Test on audited readings from weeks 10 to 12. Do not tune anything on weeks 10 to 12.
- **Week 13** has no labels. Use it only for your monitor and your judgement.

## What to do

1. **Read** the three documents in `docs/`. Write down every claim in the handover note that you plan to check.
2. **Reproduce v1.** Run `score_v1.py` on the production log. Count how many logged predictions you can reproduce.
3. **Clean and join.** Remove repeated readings. Turn every timestamp into IST and give each reading a week number. Count rows with missing features and rows v1 could not score. Join the loom register and the audit labels, and list audit IDs that match nothing. Put every count in your README.
4. **Measure v1 week by week.** On audited readings, report accuracy, **macro-F1** and per-class recall for weeks 1 to 12. Split by hall and by loom model. Plot it. Then say whether "98% accuracy" in the handover note was a fair summary, and why.
5. **Fix the monitor.** Make the two example tests pass. Then compute the drift (PSI) of every feature against the reference window, **per hall, per week**. Show it as a heatmap or a table. Also track the mix of v1 predictions and the mix of audited labels by week.
6. **Find the root causes.** Several separate things changed. For each one, fill in a row of a root-cause table:
   - what changed, the first day it shows (IST), and which halls or looms
   - which features moved, and which did not (this is often the best clue)
   - the evidence: drift numbers, the change log, the vendor bulletin, audited labels
   - the type: a **data pipeline problem**, a **new kind of machine the model never saw**, or a **real change on the shop floor**
   - what to do about it
   
   Also say which change-log entries had no visible effect, with the evidence.
7. **Fix and retrain.** Fix any pipeline problem in the data before the model sees it. Then train **v2** on data up to the end of week 9. Use `loom_register.csv` if it helps. Compare three versions on the same audited readings from weeks 10 to 12:
   - v1 as it is
   - v1 with your pipeline fix only
   - v2
   
   Report macro-F1, per-class recall, and results for Hall B and the RL-9 looms. Save v2 so anyone can rerun it (JSON like v1 is ideal; otherwise a pickle/joblib file plus exact package versions).
8. **Finish the monitor.** `monitor.py` must run from the command line on any week's file. It must report, **per hall**:
   - PSI per feature with `ok` / `WARN` / `ALERT` levels (state and justify your thresholds)
   - categories never seen in the reference window (for example a firmware version or a loom model)
   - the share of rows with missing features, and the number of repeated readings
   - the mix of v1 predictions
   - a three-line plain-English summary at the top: what needs a human today
   
   Write at least **five** passing tests, including the two examples. Cover at least: values outside the reference range, blank values, a brand-new category, and the alert levels. Turn on the GitHub Actions workflow.
9. **Run the monitor on week 13** and commit the report as `reports/week13.md`. Explain each alert in two lines or fewer.
10. **Write the memo** to the maintenance head: `memo.md`, one page at most. What happened, what it cost (for example, false alarms per week in Hall B), what you changed, when the model should be retrained, and what the monitor will catch from now on.

## What to hand in

One **public GitHub repository** with:

- `README.md`: how to reproduce your results in five commands or fewer, your cleaning counts, and the main results tables
- notebook(s) saved **with outputs visible**
- `monitor.py` and a `tests/` folder (or test files) with at least five tests, and a passing GitHub Actions run
- `reports/week13.md`, produced by your monitor
- your v2 model file and the code that trains and scores it
- `root_causes.md` (or a clear section in the README) with the root-cause table
- `memo.md`

## Also part of this project: Internship report and slides

Write your internship report (1,200 to 1,800 words) and 6 to 8 slides about all your projects so far. Follow internship_report_guide.md: for each project say what was asked, what you did, the result with real numbers, what went wrong and what you learned. Practise the talk twice, and answer the five viva questions of the guide in writing. Many colleges grade an internship on these three things.

- **Hand in:** internship_report (PDF or .md), slides (PDF) and viva_answers.md, in the same place as the rest of your work
- **Your reviewer checks:** The internship report has a section for each project with real numbers and an honest account of what went wrong, the slides fit a five-minute talk, and the viva answers are in your own words.

## How to submit

1. Make the repository public. Check the link in a private browser window.
2. Make sure the latest GitHub Actions run is green.
3. Paste the repository link into the Task 4 box on your Torodo dashboard.
4. Do not push changes after you submit until your review is complete. A person reviews every submission within 24 hours.

## How your work is checked

A reviewer will check that:

- The repository is public, the notebooks show outputs, and the README explains how to reproduce the work.
- The cleaning counts are stated: repeated readings, unscored rows, unmatched audit IDs. Weeks are computed in IST.
- There is a week-by-week table or chart of v1 macro-F1, split by hall and loom model.
- The root-cause table names each distinct change with its start date, scope, evidence, type and action, and rules out change-log entries that had no effect.
- v1, v1 with the pipeline fix, and v2 are compared on audited weeks 10 to 12 only, with macro-F1 and per-segment results.
- The latest GitHub Actions run passes with at least five tests, and `reports/week13.md` exists and is explained.
- The memo fits on one page and gives clear decisions a maintenance head can act on.

## Check yourself before you submit

- Did you convert every timestamp to IST before you assigned weeks? What changes if you don't?
- For each root cause, which features did **not** move, and what does that tell you?
- Is any of your "drift" a real change that the model is reporting correctly? Did you avoid "fixing" it?
- Did anything from weeks 10 to 12 leak into v2's training or tuning?
- Would your monitor have raised an alert in the first week of each problem?
- Could the maintenance head act on your memo without asking you a single question?

## Tools

Python 3 with numpy, pandas, scikit-learn, matplotlib and pytest. Jupyter, VS Code or Google Colab (free). Git, a free GitHub account and GitHub Actions (free for public repositories).

---

**Data notice:** all data is synthetic and created for Torodo. Tantuvi Textiles, its contractor and the logger vendor are fictional. The readings were generated by a computer model, not taken from real looms. Do not use this model to make safety decisions about real machines.
# Model-Drift-Diagnosis-Monitoring.
# Model-Drift-Diagnosis-Monitoring.
