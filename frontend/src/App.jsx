import React, { useState, useEffect } from 'react'
import Chat from './components/Chat.jsx'
import TransactionPanel from './components/TransactionPanel.jsx'
import './styles/App.css'

export default function App() {
  const [activeTab, setActiveTab] = useState('chat')
  const [spendingSummary, setSpendingSummary] = useState(null)

  useEffect(() => {
    fetch('/api/spending-summary')
      .then(r => r.json())
      .then(setSpendingSummary)
      .catch(console.error)
  }, [])

  return (
    <div className="app">
      <header className="app-header">
        <div className="header-brand">
          <div className="brand-icon">💰</div>
          <div>
            <h1>FinanceAI</h1>
            <span>Your Personal Financial Assistant</span>
          </div>
        </div>
        <nav className="header-nav">
          <button
            className={`nav-btn ${activeTab === 'chat' ? 'active' : ''}`}
            onClick={() => setActiveTab('chat')}
          >
            💬 AI Coach
          </button>
          <button
            className={`nav-btn ${activeTab === 'transactions' ? 'active' : ''}`}
            onClick={() => setActiveTab('transactions')}
          >
            📊 Transactions
          </button>
        </nav>
      </header>

      <main className="app-main">
        {spendingSummary && (
          <div className="summary-bar">
            <div className="summary-item income">
              <span className="summary-label">Income</span>
              <span className="summary-value">${spendingSummary.total_income?.toLocaleString()}</span>
            </div>
            <div className="summary-item expenses">
              <span className="summary-label">Expenses</span>
              <span className="summary-value">${spendingSummary.total_expenses?.toLocaleString()}</span>
            </div>
            <div className={`summary-item net ${spendingSummary.net >= 0 ? 'positive' : 'negative'}`}>
              <span className="summary-label">Net</span>
              <span className="summary-value">${spendingSummary.net?.toLocaleString()}</span>
            </div>
          </div>
        )}

        <div className="content-area">
          {activeTab === 'chat' ? (
            <Chat spendingSummary={spendingSummary} />
          ) : (
            <TransactionPanel />
          )}
        </div>
      </main>
    </div>
  )
}
