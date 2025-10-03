import React, { useState } from "react"

interface ChatMessage {
  sender: "user" | "bot"
  text: string
}

interface ChatResponse {
  masked_input: string
  llm_output: string
}

function Chat() {
  const [messages, setMessages] = useState<ChatMessage[]>([])
  const [input, setInput] = useState("")
  const [strategy, setStrategy] = useState("fpe")

  async function sendMessage() {
    if (!input.trim()) return

    const userMessage: ChatMessage = { sender: "user", text: input }
    setMessages((prev) => [...prev, userMessage])
    setInput("")

    try {
      const res = await fetch("/api/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ message: input, strategy }),
      })

      const data: ChatResponse = await res.json()

      const botText = `LLM: ${data.llm_output}\nMasked: ${data.masked_input}`
      const botMessage: ChatMessage = { sender: "bot", text: botText }
      setMessages((prev) => [...prev, botMessage])
    } catch (err) {
      console.error(err)
      setMessages((prev) => [...prev, { sender: "bot", text: "Error: Could not connect to backend." }])
    }
  }

  return (
    <div>
      {/* Chat Messages Area - Height increased from h-96 to h-[500px] */}
      <div className="overflow-y-auto border-none p-4 mb-4 bg-[#202123] rounded-xl" style={{height: '500px'}}>
        {messages.map((m, i) => (
          <div
            key={i}
            className={`my-3 flex items-start max-w-[95%] ${
              m.sender === "user" ? "ml-auto justify-end" : "mr-auto justify-start"
            }`}
          >
            {/* 1. Icon Box (U / AI) */}
            <div className={`w-8 h-8 flex items-center justify-center rounded-sm text-sm font-bold mr-3 flex-shrink-0 ${
              m.sender === "user" ? 'order-2 ml-2 bg-blue-600 text-white' : 'order-1 bg-green-500 text-black'
            }`}>
              {m.sender === "user" ? 'U' : 'AI'}
            </div>

            {/* 2. Message Bubble */}
            <div 
              className={`p-3 rounded-xl max-w-[85%] whitespace-pre-wrap shadow-lg ${
                m.sender === "user"
                  ? "order-1 bg-[#40414f] text-gray-200 text-left rounded-br-sm" 
                  : "order-2 text-black text-left rounded-tl-sm"
              }`}
              style={m.sender === "bot" ? {backgroundColor: '#F2F0EB'} : {}}
            >
              {m.text}
            </div>
          </div>
        ))}
      </div>

      {/* Input and Strategy Selection - Dark Theme Input */}
      <div className="flex gap-3 items-center p-3 bg-[#343541] rounded-xl shadow-lg border border-gray-700">
        <select
          className="w-28 border-none p-2 rounded-lg bg-[#40414f] text-gray-200 focus:outline-none focus:ring-2 focus:ring-green-400 shadow-sm"
          value={strategy}
          onChange={(e) => setStrategy(e.target.value)}
        >
          <option value="redact">Redact</option>
          <option value="hash">Hash</option>
          <option value="fpe">FPE</option>
        </select>
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && sendMessage()}
          className="flex-grow border-none p-3 rounded-lg bg-[#40414f] text-white placeholder-gray-400 focus:outline-none focus:ring-4 focus:ring-green-400 shadow-inner"
          placeholder="Type a message and select masking strategy..."
        />
        
        <button
          onClick={sendMessage}
          className="bg-green-600 text-white p-3 rounded-lg shadow-lg hover:bg-green-700 transition duration-150 transform hover:scale-105 font-semibold"
        >
          Send
        </button>
      </div>
    </div>
  )
}

export default Chat