import { useEffect, useState } from 'react'
import api from '../api/client'

export default function Patents() {
  const [query, setQuery] = useState('')
  const [searching, setSearching] = useState(false)
  const [error, setError] = useState('')
  const [mine, setMine] = useState([])
  const [loading, setLoading] = useState(true)

  async function loadMine() {
    const res = await api.get('/patents', { params: { mine: true } })
    setMine(res.data)
  }

  useEffect(() => {
    loadMine().finally(() => setLoading(false))
  }, [])

  async function handleSearch(e) {
    e.preventDefault()
    if (!query.trim()) return
    setSearching(true)
    setError('')
    try {
      await api.post('/patents/ingest', null, { params: { query, limit: 10 } })
      await loadMine()
    } catch (err) {
      setError(err.response?.data?.detail || 'Search failed')
    } finally {
      setSearching(false)
    }
  }

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-semibold text-slate-800">Patents</h1>
      <p className="text-slate-500 text-sm">
        Search PatentsView for patents and link them to your research profile.
      </p>

      <form onSubmit={handleSearch} className="flex gap-2">
        <input
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="e.g. battery storage"
          className="flex-1 border border-slate-300 rounded px-3 py-2 text-sm"
        />
        <button
          type="submit"
          disabled={searching}
          className="bg-blue-600 text-white rounded px-4 py-2 text-sm font-medium hover:bg-blue-700 disabled:opacity-50"
        >
          {searching ? 'Searching...' : 'Search & link'}
        </button>
      </form>
      {error && (
        <p className="text-sm text-amber-700 bg-amber-50 border border-amber-200 rounded p-3">{error}</p>
      )}

      {loading ? (
        <p className="text-slate-500">Loading...</p>
      ) : (
        <div className="bg-white rounded-lg shadow-sm divide-y divide-slate-100">
          {mine.length === 0 && <p className="p-5 text-sm text-slate-400">No patents linked yet.</p>}
          {mine.map((patent) => (
            <div key={patent.id} className="p-5">
              <p className="font-medium text-slate-800">{patent.title}</p>
              <p className="text-sm text-slate-500 mt-1">
                {patent.assignee || 'Unknown assignee'} · {patent.patent_number}
              </p>
              <p className="text-xs text-slate-400 mt-1">
                {patent.citation_count} citations · source: {patent.source}
              </p>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
