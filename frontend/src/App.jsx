import React, { useState } from 'react'
import { encodeImage, decodeImage, predictImage } from './api'

export default function App() {
  const [mode, setMode] = useState('encode')
  const [file, setFile] = useState(null)
  const [message, setMessage] = useState('')
  const [password, setPassword] = useState('')
  const [resultUrl, setResultUrl] = useState(null)
  const [decodedMessage, setDecodedMessage] = useState(null)
  const [modelInfo, setModelInfo] = useState(null)
  const [modelUrl, setModelUrl] = useState('')

  async function handleEncode(e) {
    e.preventDefault()
    if (!file || !message || !password) return alert('Provide file, message and password')

    const res = await encodeImage(file, message, password)
    const blob = await res.blob()
    const url = URL.createObjectURL(blob)
    setResultUrl(url)
  }

  async function handleDecode(e) {
    e.preventDefault()
    if (!file || !password) return alert('Provide file and password')
    const res = await decodeImage(file, password)
    const json = await res.json()
    setDecodedMessage(json.message)
  }

  async function handlePredict(e) {
    e.preventDefault()
    if (!file) return alert('Provide an image')
    const res = await predictImage(file)
    const json = await res.json()
    alert(`${json.label} (${(json.confidence*100).toFixed(2)}% confidence)`)
  }

  async function refreshModelStatus() {
    const res = await fetch(`${import.meta.env.VITE_API_BASE || 'http://localhost:8000'}/api/model/status`)
    const json = await res.json()
    setModelInfo(json)
  }

  async function handleDownloadModel(e) {
    e.preventDefault()
    if (!modelUrl) return alert('Provide model download URL')
    const res = await fetch(`${import.meta.env.VITE_API_BASE || 'http://localhost:8000'}/api/model/download`, { method: 'POST', body: new FormData(Object.assign(new FormData(), { append: () => {} })) })
    // use fetch with FormData below
  }

  return (
    <div style={{ padding: 24, fontFamily: 'Arial, sans-serif' }}>
      <h1>StegaAI — Frontend Demo</h1>
      <div style={{ marginBottom: 12 }}>
        <button onClick={() => setMode('encode')}>Encode</button>
        <button onClick={() => setMode('decode')}>Decode</button>
        <button onClick={() => setMode('predict')}>Predict</button>
      </div>

      <form onSubmit={mode === 'encode' ? handleEncode : mode === 'decode' ? handleDecode : handlePredict}>
        <div style={{ marginBottom: 8 }}>
          <input type="file" accept="image/*" onChange={e => setFile(e.target.files[0])} />
        </div>

        {mode === 'encode' && (
          <>
            <div>
              <textarea placeholder="Secret message" value={message} onChange={e => setMessage(e.target.value)} />
            </div>
            <div>
              <input placeholder="Password" type="password" value={password} onChange={e => setPassword(e.target.value)} />
            </div>
            <div style={{ marginTop: 8 }}>
              <button type="submit">Encode</button>
            </div>
          </>
        )}

        {mode === 'decode' && (
          <>
            <div>
              <input placeholder="Password" type="password" value={password} onChange={e => setPassword(e.target.value)} />
            </div>
            <div style={{ marginTop: 8 }}>
              <button type="submit">Decode</button>
            </div>
            {decodedMessage && (
              <div style={{ marginTop: 8 }}>
                <strong>Decoded:</strong>
                <pre>{decodedMessage}</pre>
              </div>
            )}
          </>
        )}

        {mode === 'predict' && (
          <div style={{ marginTop: 8 }}>
            <button type="submit">Predict</button>
          </div>
        )}
      </form>

      <div style={{ marginTop: 16 }}>
        <h3>Model</h3>
        <button onClick={refreshModelStatus}>Refresh model status</button>
        {modelInfo && (
          <div>
            <div>Exists: {String(modelInfo.exists)}</div>
            <div>Path: {modelInfo.path}</div>
            <div>Size: {modelInfo.size} bytes</div>
          </div>
        )}

        <div style={{ marginTop: 8 }}>
          <input placeholder="Model URL" value={modelUrl} onChange={e => setModelUrl(e.target.value)} style={{ width: 400 }} />
          <button onClick={async (e) => {
            e.preventDefault()
            if (!modelUrl) return alert('Model URL required')
            const form = new FormData()
            form.append('url', modelUrl)
            const r = await fetch(`${import.meta.env.VITE_API_BASE || 'http://localhost:8000'}/api/model/download`, { method: 'POST', body: form })
            const j = await r.json()
            alert(j.success ? 'Downloaded' : 'Failed')
            refreshModelStatus()
          }}>Download</button>
        </div>
      </div>

      {resultUrl && (
        <div style={{ marginTop: 16 }}>
          <h3>Stego image</h3>
          <img src={resultUrl} alt="stego" style={{ maxWidth: '100%' }} />
          <div>
            <a href={resultUrl} download>Download stego image</a>
          </div>
        </div>
      )}
    </div>
  )
}
