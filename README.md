# malibu-sdk-python

Zero-dependency Python SDK for [Malibu](https://malibu.tech), an OpenAI-compatible router serving 52+ uncensored, hardware-attested Intel TDX / NVIDIA TEE, and frontier models from `https://api.malibu.tech/v1`.

Get an API key at [malibu.tech/console/keys](https://malibu.tech/console/keys/?ref=ghsdkpy) (1M free tokens/day on `zai-org/glm-5.3-flash-uncensored`, plus Malibu Plans: Starter Plan, Builder Plan, Pro Plan, Max Plan).

## Install

```bash
pip install malibu-ai
```

## Quick Start (Python)

```python
from malibu_ai import MalibuClient

client = MalibuClient()
res = client.chat([{"role": "user", "content": "Hello Malibu"}])
print(res["choices"][0]["message"]["content"])
```

## Featured Models

- `deepseek/deepseek-v4.1-flash` (default)
- `deepseek/deepseek-v4.1-flash-uncensored`
- `deepseek/deepseek-v4.1-flash-uncensored-tee`
- `zai-org/glm-5.3-flash-uncensored`
- `moonshotai/kimi-k3.1-pro-uncensored`
- `claude-sonnet-5-5`
- `gpt-6.2-astra`

## Links

- API Keys: https://malibu.tech/console/keys/?ref=ghsdkpy
- Endpoint: `https://api.malibu.tech/v1`
- Agent Skill: https://get.malibu.tech/skill.md
