import { useEffect, useState } from 'react'
import api from '../api/client'

const EMPTY_FORM = {
  organization_name: '',
  organization_type: '',
  bio: '',
  research_domains: '',
  keywords: '',
  technology_areas: '',
}

function toArray(value) {
  return value
    .split(',')
    .map((v) => v.trim())
    .filter(Boolean)
}

function profileToForm(profile) {
  return {
    organization_name: profile.organization_name || '',
    organization_type: profile.organization_type || '',
    bio: profile.bio || '',
    research_domains: profile.research_domains.join(', '),
    keywords: profile.keywords.join(', '),
    technology_areas: profile.technology_areas.join(', '),
  }
}

export default function Profile() {
  const [profile, setProfile] = useState(null)
  const [form, setForm] = useState(EMPTY_FORM)
  const [exists, setExists] = useState(false)
  const [loading, setLoading] = useState(true)
  const [saving, setSaving] = useState(false)
  const [message, setMessage] = useState('')

  useEffect(() => {
    api
      .get('/profiles/me')
      .then((res) => {
        setProfile(res.data)
        setForm(profileToForm(res.data))
        setExists(true)
      })
      .catch((err) => {
        if (err.response?.status !== 404) throw err
      })
      .finally(() => setLoading(false))
  }, [])

  function update(field, value) {
    setForm((f) => ({ ...f, [field]: value }))
  }

  async function handleSubmit(e) {
    e.preventDefault()
    setSaving(true)
    setMessage('')
    const payload = {
      organization_name: form.organization_name || null,
      organization_type: form.organization_type || null,
      bio: form.bio || null,
      research_domains: toArray(form.research_domains),
      keywords: toArray(form.keywords),
      technology_areas: toArray(form.technology_areas),
    }
    try {
      const res = exists
        ? await api.put('/profiles/me', payload)
        : await api.post('/profiles/me', payload)
      setProfile(res.data)
      setForm(profileToForm(res.data))
      setExists(true)
      setMessage('Profile saved.')
    } catch (err) {
      setMessage(err.response?.data?.detail || 'Failed to save profile')
    } finally {
      setSaving(false)
    }
  }

  if (loading) return <p className="text-slate-500">Loading profile...</p>

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-semibold text-slate-800">Research Profile</h1>

      <form onSubmit={handleSubmit} className="bg-white rounded-lg shadow-sm p-6 space-y-4">
        {message && <p className="text-sm text-blue-700">{message}</p>}
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <Field label="Organization name" value={form.organization_name} onChange={(v) => update('organization_name', v)} />
          <Field label="Organization type" value={form.organization_type} onChange={(v) => update('organization_type', v)} placeholder="university, startup, enterprise..." />
        </div>
        <div>
          <label className="block text-sm font-medium text-slate-600 mb-1">Bio</label>
          <textarea
            value={form.bio}
            onChange={(e) => update('bio', e.target.value)}
            rows={3}
            className="w-full border border-slate-300 rounded px-3 py-2 text-sm"
          />
        </div>
        <Field label="Research domains (comma-separated)" value={form.research_domains} onChange={(v) => update('research_domains', v)} />
        <Field label="Keywords (comma-separated)" value={form.keywords} onChange={(v) => update('keywords', v)} />
        <Field label="Technology areas (comma-separated)" value={form.technology_areas} onChange={(v) => update('technology_areas', v)} />
        <button
          type="submit"
          disabled={saving}
          className="bg-blue-600 text-white rounded px-4 py-2 text-sm font-medium hover:bg-blue-700 disabled:opacity-50"
        >
          {saving ? 'Saving...' : exists ? 'Update profile' : 'Create profile'}
        </button>
      </form>

      {profile && (
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <ListCard title="Linked publications" items={profile.publications.map((p) => p.title)} />
          <ListCard title="Linked patents" items={profile.patents.map((p) => p.title)} />
        </div>
      )}
    </div>
  )
}

function Field({ label, value, onChange, placeholder }) {
  return (
    <div>
      <label className="block text-sm font-medium text-slate-600 mb-1">{label}</label>
      <input
        value={value}
        onChange={(e) => onChange(e.target.value)}
        placeholder={placeholder}
        className="w-full border border-slate-300 rounded px-3 py-2 text-sm"
      />
    </div>
  )
}

function ListCard({ title, items }) {
  return (
    <div className="bg-white rounded-lg shadow-sm p-5">
      <h2 className="font-semibold text-slate-800 mb-2">{title}</h2>
      {items.length === 0 ? (
        <p className="text-sm text-slate-400">None linked yet.</p>
      ) : (
        <ul className="text-sm text-slate-700 space-y-1 list-disc list-inside">
          {items.map((item, i) => (
            <li key={i}>{item}</li>
          ))}
        </ul>
      )}
    </div>
  )
}
