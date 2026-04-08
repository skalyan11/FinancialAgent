import React from 'react'
import ReactMarkdown from 'react-markdown'

export default function MessageBubble({ message }) {
  const isAssistant = message.role === 'assistant'

  return (
    <div className={`message ${isAssistant ? 'assistant' : 'user'}`}>
      {isAssistant && <div className="avatar assistant-avatar">🤖</div>}
      <div className={`bubble ${isAssistant ? 'assistant-bubble' : 'user-bubble'}`}>
        {isAssistant ? (
          <ReactMarkdown>{message.content}</ReactMarkdown>
        ) : (
          <p>{message.content}</p>
        )}
      </div>
      {!isAssistant && <div className="avatar user-avatar">👤</div>}
    </div>
  )
}
