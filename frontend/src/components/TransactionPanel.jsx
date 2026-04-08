import React, { useState, useEffect } from 'react'
import SpendingChart from './SpendingChart.jsx'
import '../styles/TransactionPanel.css'

const CATEGORY_COLORS = {
  'Food & Dining': '#FF6B6B',
  'Transportation': '#4ECDC4',
  'Shopping': '#45B7D1',
  'Entertainment': '#96CEB4',
  'Utilities': '#FFEAA7',
  'Healthcare': '#DDA0DD',
  'Housing': '#98D8C8',
  'Income': '#6BCB77',
}

const CATEGORY_ICONS = {
  'Food & Dining': '🍔',
  'Transportation': '🚗',
  'Shopping': '🛍️',
  'Entertainment': '🎬',
  'Utilities': '💡',
  'Healthcare': '💊',
  'Housing': '🏠',
  'Income': '💰',
}

export default function TransactionPanel() {
  const [transactions, setTransactions] = useState([])
  const [summary, setSummary] = useState(null)
  const [filter, setFilter] = useState('All')
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    Promise.all([
      fetch('/api/transactions?limit=100').then(r => r.json()),
      fetch('/api/spending-summary').then(r => r.json()),
    ]).then(([txnData, summaryData]) => {
      setTransactions(txnData.transactions)
      setSummary(summaryData)
      setLoading(false)
    })
  }, [])

  const categories = ['All', 'Income', ...Object.keys(CATEGORY_COLORS).filter(c => c !== 'Income')]
  const filtered = filter === 'All' ? transactions : transactions.filter(t => t.category === filter)

  if (loading) return <div className="loading-state">Loading transactions...</div>

  return (
    <div className="transaction-panel">
      <div className="panel-left">
        <div className="chart-section">
          <h2>Spending Breakdown</h2>
          {summary && <SpendingChart data={summary.by_category} colors={CATEGORY_COLORS} />}
        </div>

        {summary && (
          <div className="category-breakdown">
            <h3>By Category</h3>
            {Object.entries(summary.by_category).map(([cat, amt]) => (
              <div key={cat} className="category-row">
                <div className="cat-info">
                  <span className="cat-icon">{CATEGORY_ICONS[cat] || '📦'}</span>
                  <span className="cat-name">{cat}</span>
                </div>
                <div className="cat-bar-wrap">
                  <div
                    className="cat-bar"
                    style={{
                      width: `${Math.min((amt / summary.total_expenses) * 100, 100)}%`,
                      backgroundColor: CATEGORY_COLORS[cat] || '#ccc'
                    }}
                  />
                </div>
                <span className="cat-amount">${amt.toLocaleString()}</span>
              </div>
            ))}
          </div>
        )}
      </div>

      <div className="panel-right">
        <div className="filter-row">
          <h2>Recent Transactions</h2>
          <select
            className="category-filter"
            value={filter}
            onChange={e => setFilter(e.target.value)}
          >
            {categories.map(c => <option key={c}>{c}</option>)}
          </select>
        </div>

        <div className="transactions-list">
          {filtered.slice(0, 60).map(txn => (
            <div key={txn.id} className="txn-row">
              <div className="txn-icon">{CATEGORY_ICONS[txn.category] || '📦'}</div>
              <div className="txn-details">
                <span className="txn-merchant">{txn.merchant}</span>
                <span className="txn-meta">{txn.date} · {txn.category}</span>
              </div>
              <span className={`txn-amount ${txn.amount > 0 ? 'positive' : 'negative'}`}>
                {txn.amount > 0 ? '+' : ''}${Math.abs(txn.amount).toFixed(2)}
              </span>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}
