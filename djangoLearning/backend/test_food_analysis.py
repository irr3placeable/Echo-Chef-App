from openai import OpenAI

client = OpenAI()

image_url = "https://cdn.prod.website-files.com/5e0a55b8a0c990d3ec19feee/62869d565e7424670b5cf978_measuring%20food%20thumbnail.jpg"

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": (
                        "Please analyze the contents of the image and list the ingredients, "
                        "foods, and quantities (e.g., cups, ounces, milliliters). "
                        "Only output the list—no extra commentary."
                    ),
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": image_url
                    },
                },
            ],
        }
    ],
)

# The raw response object
print(response.choices[0])

# And to print just the assistant’s reply:
reply = response.choices[0].message.content
print(reply)
