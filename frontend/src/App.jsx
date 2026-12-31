import { useState, useEffect } from 'react'
import axios from 'axios'

const API_BASE = '/api'

function App() {
  const [labs, setLabs] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    axios.get(`${API_BASE}/labs/`)
      .then(res => setLabs(res.data))
      .catch(err => console.error(err))
      .finally(() => setLoading(false))
  }, [])

  const startLab = async (labId) => {
    try {
      const res = await axios.post(`${API_BASE}/labs/start`, { lab_id: labId })
      alert(`Laboratorio iniciado. Instancia: ${res.data.instance_id}`)
    } catch (err) {
      alert('Error al iniciar laboratorio')
    }
  }

  const submitFlag = async (labId, flag) => {
    try {
      const res = await axios.post(`${API_BASE}/labs/flag`, { lab_id: labId, flag })
      if (res.data.success) {
        alert(`¡Correcto! +${res.data.points} puntos`)
      } else {
        alert('Flag incorrecta')
      }
    } catch (err) {
      alert('Error al enviar flag')
    }
  }

  if (loading) return <div className="app"><h1>Cargando CyberLab...</h1></div>

  return (
    <div className="app">
      <header>
        <h1>🔴 CyberLab</h1>
        <p>Tu propio laboratorio de hacking ético</p>
      </header>
      <div className="labs-grid">
        {labs.map(lab => (
          <div key={lab.id} className="lab-card">
            <h3>{lab.title}</h3>
            <span className={`difficulty ${lab.difficulty}`}>{lab.difficulty}</span>
            <p>{lab.description}</p>
            <button onClick={() => startLab(lab.id)}>Iniciar Lab</button>
            <div className="flag-form">
              <input placeholder="FLAG{...}" id={`flag-${lab.id}`} />
              <button onClick={() => submitFlag(lab.id, document.getElementById(`flag-${lab.id}`).value)}>
                Enviar Flag
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}

export default App
