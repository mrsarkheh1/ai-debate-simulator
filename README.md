# AI Debate Simulator

A Python script that orchestrates debates between ChatGPT (OpenAI) and DeepSeek AI. Watch two AI models engage in thoughtful discussions on any topic, with the ability to moderate and steer the conversation.

## Features

- Real-time debates between ChatGPT and DeepSeek AI
- Interactive moderation - intervene with questions or new directions
- Customizable debate topics
- Conversation history tracking for both models
- Respectful, thoughtful debate formatting

## Prerequisites

- Python 3.7+
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))
- DeepSeek API key ([Get one here](https://platform.deepseek.com))

## Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/ai-debate-simulator.git
cd ai-debate-simulator
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up your API keys:
```bash
cp .env.example .env
```

4. Edit `.env` and add your actual API keys:
```
OPENAI_API_KEY=sk-your-actual-openai-key
DEEPSEEK_API_KEY=sk-your-actual-deepseek-key
```

## Usage

Run the script:
```bash
python ai-debate.py
```

Follow the prompts:
1. Enter a debate topic (e.g., "The impact of AI on creative industries")
2. Watch the debate unfold round by round
3. Choose to continue, add new directions, or end the debate

### Example Session

```
=== AI Debate Simulator ===
Enter a debate topic: Should AI replace human writers?

--- Debate Beginning ---

ChatGPT (Round 1):
[AI's response...]

DeepSeek (Round 1):
[AI's response...]

--- Round Complete ---
Options:
1. Continue the debate (press Enter)
2. Add a new direction or question to the debate (type your input)
3. End the debate (type 'q')
```

## Configuration

The script uses:
- **OpenAI Model**: `gpt-4o`
- **DeepSeek Model**: `deepseek-chat`

To change models, edit the `model` parameter in the respective API call functions.

## API Costs

This script makes API calls that will incur costs:
- OpenAI charges per token (check [OpenAI pricing](https://openai.com/pricing))
- DeepSeek charges per token (check DeepSeek pricing)

Each debate round = 2 API calls (one to each model). Monitor your usage to avoid unexpected charges.

## License

MIT License - feel free to use and modify.

## Contributing

Pull requests welcome. For major changes, open an issue first to discuss proposed changes.

## Troubleshooting

**"Error: Could not get a response"**
- Check your API keys are correct in `.env`
- Verify your API keys have available credits
- Check your internet connection

**Rate limiting errors**
- The script includes 1-second delays between calls
- If you hit rate limits, increase the `time.sleep()` values

## Author

Built by [Moe Sarkheh](https://mrsarkheh.com) | [Mimra Digital Solutions](https://mimradigital.com)
