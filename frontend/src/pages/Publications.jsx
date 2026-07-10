import { useEffect, useState } from 'react'
import api from '../api/client'

export default function Publications() {
  const [query, setQuery] = useState('')
  const [searching, setSearching] = useState(false)
  const [error, setError] = useState('')
  const [mine, setMine] = useState([])
  const [loading, setLoading] = useState(true)

  async function loadMine() {
    const res = await api.get('/publications', { params: { mine: true } })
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
      await api.post('/publications/ingest', null, { params: { query, limit: 10 } })
      await loadMine()
    } catch (err) {
      setError(err.response?.data?.detail || 'Search failed')
    } finally {
      setSearching(false)
    }
  }

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-semibold text-slate-800">Publications</h1>
      <p className="text-slate-500 text-sm">
        Search OpenAlex for publications and link them to your research profile.
      </p>

      <form onSubmit={handleSearch} className="flex gap-2">
        <input
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="e.g. deep learning genomics"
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
      {error && <p className="text-sm text-red-600">{error}</p>}

      {loading ? (
        <p className="text-slate-500">Loading...</p>
      ) : (
        <div className="bg-white rounded-lg shadow-sm divide-y divide-slate-100">
          {mine.length === 0 && <p className="p-5 text-sm text-slate-400">No publications linked yet.</p>}
          {mine.map((pub) => (
            <div key={pub.id} className="p-5">
              <p className="font-medium text-slate-800">{pub.title}</p>
              <p className="text-sm text-slate-500 mt-1">
                {pub.authors.join(', ') || 'Unknown authors'} {pub.venue && `· ${pub.venue}`}{' '}
                {pub.publication_date && `· ${pub.publication_date}`}
              </p>
              <p className="text-xs text-slate-400 mt-1">
                {pub.citation_count} citations · source: {pub.source}
              </p>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
