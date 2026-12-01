from interview_ai.optimization_engine import optimize_interview
from interview_ai.transcript_optimizer import clean_transcript
from interview_ai.scoring_optimizer import normalize

text = "  um   I   worked   on Python   projects.... "

print(optimize_interview(text))

print(clean_transcript(text))

print(normalize(104))