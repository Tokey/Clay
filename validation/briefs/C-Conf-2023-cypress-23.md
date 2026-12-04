# Study notes: Machine Learning Prediction of Just Dance Exergame Enjoyment from Mobile Sensor Data

Venue/year: Proceedings of the IEEE Conference on Games (COG) 2023
Original length: about 2116 words

## Abstract (summary of the study; do not copy its sentences)
This study explored the prediction of the Just Dance exergame enjoyment from accelerometer and gyroscope sensor data gathered from the user’s smartphone as they played the game. Machine learning modeling utilized standard steps including data pre-processing, feature extraction and selection, and machine learning classification. The Naive Bayes classification algorithm achieved the best results, achieving 75% accuracy for binary classification of enjoyment E-scores. The most predictive features were the energy in the 0.5 to 3 Gz range, windowed energy in the 0.5 to 3 Hz range and radio spectral peak using a Discrete Cosine Transform (DCT). Our results are preliminary but encouraging.

## Section headings of the original
- I INTRODUCTION
- II RELATED WORK
- B Implicit indicators of enjoyment/interest:
- C Physiological indicators of enjoyment/interest:
- D Just Dance Gameplay
- E Immersive Experience Questionnaire
- A Pilot Data Gathering Study
- B Just Dance Experiments
- D Data Pre-Processing
- E Feature Extraction
- F Machine Learning Classification
- A Participant Demographics
- E Machine Learning E-Score Classification Results
- VI CONCLUSION AND FUTURE WORK

## Figure and table captions of the original (what was measured and shown)
- Fig. 1. Screenshot from Just Dance Exergame
- Fig. 2. A taxonomy of exergames (adapted from Agu et al. [18])
- Figure 3 presents and overview of our proposed approach. Raw data from the smartphone of the user is segmented, features are extracted and then classified using traditional machine learning classifiers.
- Fig. 3. Overview of our Machine Learning Pipeline for Predicting User Enjoyment of the Just Dance Exergame
- Fig. 4. Summary of Pre-processing Approaches Explored for Predicting User Enjoyment of the Just Dance Exergame
- Fig. 5. Age Distribution of Participants in Just Dance Study
- Fig. 6. Average Number of Hours of Physical Activity Per Week for Participants
- Fig. 7. Sample Accelerometer Sensor Data Magnitude for Just Dance over Time
- Figure 5 shows the age distribution of participants in the Just Dance Study. Most participants were students at our university, hence, ages fell between the ages of 18 and 23 years, with 21 years being the most common age.
- Figure 6 shows the number of hours of physical activity for participants per week. Most of the participants exercised between zero to five hours of physical activity per week.
- Figure 7 shows sample sensor data collected during gameplay for Just Dance showing typical values for energetic dancing, and values before and after the song as well as lulls in the song.
- Fig. 8. Gender-specific Box Plots of E-scores
- Fig. 9. Box Plots of Participant Enjoyment vs. E-score
- Fig. 10. Box Plots of Number of Hours of Physical Activity per Week vs. E-scores