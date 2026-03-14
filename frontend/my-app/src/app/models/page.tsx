"use client"

import { useState } from "react"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { Button } from "@/components/ui/button"
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select"
import { Slider } from "@/components/ui/slider"
import { Switch } from "@/components/ui/switch"

interface ModelConfig {
  provider: string
  model: string
  apiKey: string
  baseUrl: string
  temperature: number
  maxTokens: number
  streamResponse: boolean
}

const providers = [
  { id: "openai", name: "OpenAI", models: ["gpt-4", "gpt-4-turbo", "gpt-3.5-turbo"] },
  { id: "anthropic", name: "Anthropic", models: ["claude-3-opus", "claude-3-sonnet", "claude-3-haiku"] },
  { id: "azure", name: "Azure OpenAI", models: ["gpt-4", "gpt-35-turbo"] },
  { id: "ollama", name: "Ollama", models: ["llama2", "llama3", "mistral", "codellama"] },
]

export default function ModelsPage() {
  const [config, setConfig] = useState<ModelConfig>({
    provider: "",
    model: "",
    apiKey: "",
    baseUrl: "",
    temperature: 0.7,
    maxTokens: 2048,
    streamResponse: false,
  })

  const selectedProvider = providers.find(p => p.id === config.provider)

  const handleSave = async () => {
    try {
      const response = await fetch("http://localhost:8000/api/llm/models", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(config),
      })
      
      if (response.ok) {
        alert("Configuration saved successfully!")
      } else {
        alert("Failed to save configuration")
      }
    } catch (error) {
      console.error("Error saving configuration:", error)
      alert("Error saving configuration")
    }
  }

  const testConnection = async () => {
    try {
      const response = await fetch("http://localhost:8000/api/llm/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          messages: [{ role: "user", content: "Hello" }],
          config: config,
        }),
      })
      
      if (response.ok) {
        alert("Connection test successful!")
      } else {
        alert("Connection test failed")
      }
    } catch (error) {
      console.error("Error testing connection:", error)
      alert("Error testing connection")
    }
  }

  return (
    <div className="container mx-auto py-8 px-4">
      <div className="mb-8">
        <h1 className="text-3xl font-bold mb-2">Model Configuration</h1>
        <p className="text-muted-foreground">
          Configure your LLM providers and model settings for your agents.
        </p>
      </div>

      <div className="grid gap-6">
        <Card>
          <CardHeader>
            <CardTitle>Provider Settings</CardTitle>
            <CardDescription>
              Select your LLM provider and configure authentication.
            </CardDescription>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="grid grid-cols-2 gap-4">
              <div className="space-y-2">
                <Label htmlFor="provider">Provider</Label>
                <Select
                  value={config.provider}
                  onValueChange={(value) =>
                    setConfig({ ...config, provider: value, model: "" })
                  }
                >
                  <SelectTrigger>
                    <SelectValue placeholder="Select provider" />
                  </SelectTrigger>
                  <SelectContent>
                    {providers.map((provider) => (
                      <SelectItem key={provider.id} value={provider.id}>
                        {provider.name}
                      </SelectItem>
                    ))}
                  </SelectContent>
                </Select>
              </div>

              <div className="space-y-2">
                <Label htmlFor="model">Model</Label>
                <Select
                  value={config.model}
                  onValueChange={(value) =>
                    setConfig({ ...config, model: value })
                  }
                  disabled={!config.provider}
                >
                  <SelectTrigger>
                    <SelectValue placeholder="Select model" />
                  </SelectTrigger>
                  <SelectContent>
                    {selectedProvider?.models.map((model) => (
                      <SelectItem key={model} value={model}>
                        {model}
                      </SelectItem>
                    ))}
                  </SelectContent>
                </Select>
              </div>
            </div>

            <div className="space-y-2">
              <Label htmlFor="apiKey">API Key</Label>
              <Input
                id="apiKey"
                type="password"
                placeholder="Enter your API key"
                value={config.apiKey}
                onChange={(e) =>
                  setConfig({ ...config, apiKey: e.target.value })
                }
              />
            </div>

            <div className="space-y-2">
              <Label htmlFor="baseUrl">Base URL (Optional)</Label>
              <Input
                id="baseUrl"
                placeholder="https://api.example.com/v1"
                value={config.baseUrl}
                onChange={(e) =>
                  setConfig({ ...config, baseUrl: e.target.value })
                }
              />
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Generation Parameters</CardTitle>
            <CardDescription>
              Configure how the model generates responses.
            </CardDescription>
          </CardHeader>
          <CardContent className="space-y-6">
            <div className="space-y-4">
              <div className="flex items-center justify-between">
                <Label htmlFor="temperature">Temperature</Label>
                <span className="text-sm text-muted-foreground">
                  {config.temperature}
                </span>
              </div>
              <Slider
                id="temperature"
                min={0}
                max={2}
                step={0.1}
                value={[config.temperature]}
                onValueChange={(value) =>
                  setConfig({ ...config, temperature: value[0] })
                }
              />
              <p className="text-sm text-muted-foreground">
                Controls randomness: Lower values are more deterministic, higher
                values are more creative.
              </p>
            </div>

            <div className="space-y-4">
              <div className="flex items-center justify-between">
                <Label htmlFor="maxTokens">Max Tokens</Label>
                <span className="text-sm text-muted-foreground">
                  {config.maxTokens}
                </span>
              </div>
              <Slider
                id="maxTokens"
                min={256}
                max={8192}
                step={256}
                value={[config.maxTokens]}
                onValueChange={(value) =>
                  setConfig({ ...config, maxTokens: value[0] })
                }
              />
            </div>

            <div className="flex items-center justify-between">
              <div className="space-y-1">
                <Label htmlFor="streamResponse">Stream Response</Label>
                <p className="text-sm text-muted-foreground">
                  Receive the response as a stream of tokens.
                </p>
              </div>
              <Switch
                id="streamResponse"
                checked={config.streamResponse}
                onCheckedChange={(checked) =>
                  setConfig({ ...config, streamResponse: checked })
                }
              />
            </div>
          </CardContent>
        </Card>

        <div className="flex gap-4">
          <Button onClick={handleSave} className="flex-1">
            Save Configuration
          </Button>
          <Button onClick={testConnection} variant="outline">
            Test Connection
          </Button>
        </div>
      </div>
    </div>
  )
}
