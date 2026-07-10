import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import api from '../api/client'
import { useAuth } from '../context/AuthContext'

const ROLE_COPY = {
  researcher: 'Track your research profile, publications, and patent activity.',
  startup_founder: 'Track your innovation portfolio and commercialization signal.',
  innovation_manager: 'Monitor researcher and startup portfolios across the organization.',
  administrator: 'Manage users and oversee platform-wide activity.',
}

export default function Dashboard() {
  const { user } = useAuth()
  const [profile, setProfile] = useState(null)
  const [profileMissing, setProfileMissing] = useState(false)
  const [publicationCount, setPublicationCount] = useState(0)
  const [patentCount, setPatentCount] = useState(0)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    async function load() {
      try {
        const res = await api.get('/profiles/me')
        setProfile(res.data)
        setPublicationCount(res.data.publications.length)
        setPatentCount(res.data.patents.length)
      } catch (err) {
        if (err.response?.status === 404) {
          setProfileMissing(true)
        }
      } finally {
        setLoading(false)
      }
    }
    load()
  }, [])

  if (loading) {
    return <p className="text-slate-500">Loading dashboard...</p>
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-semibold text-slate-800">Welcome, {user.full_name}</h1>
        <p className="text-slate-500 mt-1">{ROLE_COPY[user.role]}</p>
      </div>

      {profileMissing && (
        <div className="bg-amber-50 border border-amber-200 text-amber-800 rounded-lg p-4 flex items-center justify-between">
          <p className="text-sm">You haven't created a research profile yet.</p>
          <Link to="/profile" className="text-sm font-medium text-amber-900 underline">
            Create profile
          </Link>
        </div>
      )}

      <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
        <StatCard label="Research domains" value={profile?.research_domains.length ?? 0} />
        <StatCard label="Linked publications" value={publicationCount} />
        <StatCard label="Linked patents" value={patentCount} />
      </div>

      {profile && (
        <div className="bg-white rounded-lg shadow-sm p-6">
          <h2 className="font-semibold text-slate-800 mb-3">Profile summary</h2>
          <dl className="grid grid-cols-2 gap-y-2 text-sm">
            <dt className="text-slate-500">Organization</dt>
            <dd className="text-slate-800">{profile.organization_name || '—'}</dd>
            <dt className="text-slate-500">Research domains</dt>
            <dd className="text-slate-800">{profile.research_domains.join(', ') || '—'}</dd>
            <dt className="text-slate-500">Keywords</dt>
            <dd className="text-slate-800">{profile.keywords.join(', ') || '—'}</dd>
          </dl>
        </div>
      )}
    </div>
  )
}

function StatCard({ label, value }) {
  return (
    <div className="bg-white rounded-lg shadow-sm p-5">
      <p className="text-sm text-slate-500">{label}</p>
      <p className="text-3xl font-semibold text-slate-800 mt-1">{value}</p>
    </div>
  )
}
