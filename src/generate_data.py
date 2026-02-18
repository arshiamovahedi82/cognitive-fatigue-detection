import numpy as np
import pandas as pd

np.random.seed(42)

n_samples = 1000

typing_speed = np.random.normal(5, 1.5, n_samples)
error_rate = np.random.normal(0.1, 0.05, n_samples)
pause_frequency = np.random.normal(3, 1, n_samples)
mouse_variance = np.random.normal(50, 15, n_samples)
session_duration = np.random.normal(60, 20, n_samples)

# ساختن امتیاز خستگی ترکیبی
fatigue_score = (
    -typing_speed
    + error_rate * 10
    + pause_frequency
    + mouse_variance / 50
    + session_duration / 60
)

# تبدیل به کلاس
labels = np.digitize(fatigue_score, bins=[1, 3])

df = pd.DataFrame({
    "typing_speed": typing_speed,
    "error_rate": error_rate,
    "pause_frequency": pause_frequency,
    "mouse_variance": mouse_variance,
    "session_duration": session_duration,
    "label": labels
})

df.to_csv("data/fatigue_data.csv", index=False)

print("Dataset created successfully!")