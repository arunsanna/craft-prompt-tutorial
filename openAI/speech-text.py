from openai import OpenAI
client = OpenAI()

# audio_file= open("./hhs.m4a", "rb")
# transcription = client.audio.transcriptions.create(
#   model="whisper-1", 
#   file=audio_file
# )
# print(transcription.text)

with open("notes.txt", "r") as file:
  text = file.read()

response = client.chat.completions.create(
  model="gpt-3.5-turbo",
  messages=[
    {
      "role": "system",
      "content": "create a summary from the text file provided and provide me in points"
    },
    {
      "role": "user",
      "content": text
    }
  ]
)

print(response.choices[0].message.content)

https://ai.gov/
https://ai.cms.gov/
https://ai.cms.gov/assets/CMS_AI_Playbook_2_Final.pdf
https://www.hhs.gov/sites/default/files/hhs-trustworthy-ai-playbook.pdf
Xingjia Wu, a Data Scientist who manages the AI Explorer Program
https://www.cms.gov/data-research/monitoring-programs/medicare-fee-service-compliance-programs/prior-authorization-and-pre-claim-review-initiatives
https://www.cms.gov/files/document/prior-authorization-and-pre-claim-review-program-statistics.pdf
https://www.mckinsey.com/industries/healthcare/our-insights/ai-ushers-in-next-gen-prior-authorization-in-healthcare
