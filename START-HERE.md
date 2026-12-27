# Start here: Task 4, Model Drift Diagnosis and Monitoring

This is all you need for your certificate. `README.md` describes the full project. It is optional, for those who want to do more.

## Steps

1. **Read the story.** Read docs/handover_note_v1.md. A model worked well at first and got worse later. Write down one possible reason.
2. **Join the data.** In Google Colab, load data/production_log.csv and data/verified_labels.csv. Join them by reading_id. Remove readings that appear twice.
3. **Compare old and new.** data/reference_window.csv shows the data the model learned from. For rms_g, kurtosis and spectral_centroid_hz, compare the average with the production data.
4. **Draw it by week.** Draw the weekly average of these three values for each hall. Where does a line jump?
5. **Find the reason.** Read docs/plant_change_log.md. Which change fits the date and the hall of the jump?
6. **Score the drift.** Write a small function that gives "OK", "watch" or "alarm", depending on how far the weekly average is from the old average. Say how you chose the limits.
7. **Test your alarm.** Run it on data/incoming_week13.csv. What does it say for each hall?
8. **Write to the factory.** In 8 to 12 sentences: what happened, since when, and what should be done?

## What you submit

- A link to your Colab notebook, with the charts visible
- Your message to the factory, in the same place

Write this title at the top of your work: **Task 4: Model Drift Diagnosis and Monitoring**

Paste one link that opens without signing in into Task 4 on your Torodo dashboard. More links go into the note for your reviewer.

## What your reviewer looks for

- The charts show three values by week and hall.
- The reason fits both the date and the place.
- The alarm runs on the week 13 file.
