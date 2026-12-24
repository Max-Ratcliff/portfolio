---
company: "NASA Jet Propulsion Laboratory"
role: "Robotics Machine Learning Intern"
dateStart: "06/01/2026"
dateEnd: "Aug 2026"
---

I built a Python pipeline to generate training data for a Mars vision-language model. Whisper often misheard the names scientists gave to features on Mars. A misspelled name could leave part of the scientific discussion out of a training example.

I used fuzzy matching to flag possible errors. A language model then used a dictionary of target names to correct the transcripts.

For each corrected name, I gathered every mention across discussions and mission logs. I then retrieved all the rover images associated with that target.

The same target could appear from different angles and distances. Each image already had coordinates marking the target in that view. I passed the image, coordinates and collected text to the captioning model so it knew which feature to describe. The pipeline generated short and detailed captions and question-answer pairs.
