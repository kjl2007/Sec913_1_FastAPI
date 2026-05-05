import { useState } from 'react'
import axios from 'axios'
import reactLogo from './assets/react.svg'
import viteLogo from './assets/vite.svg'
import heroImg from './assets/hero.png'
import './App.css'

function App() {
  const [products, setProducts] = useState([])

  const [UserStatus, setUserStatus ] = useState(0)
  const [UserRole, setUserRole ] = useState(0)
  const [UserPendingTask, setUserPendingTask ] = useState(0)

  const username = "admin"
  const password = "admin123"
  // const username = "student"
  // const password = "student123"
  // const username = "staff"
  // const password = "staff123"
  
  const fetchProducts = async () => {
    try {
      const response = await axios.get("http://127.0.0.1:8000/products")
      setProducts(response.data)
    } catch (error) {
      console.error("Error fetching data:", error)
    }
  }

 const fetchDummyProducts = async () => {
    try {
      const response = await axios.get("https://dummyjson.com/products")
      setProducts(response.data.products)
    } catch (error) {
      console.error("Error fetching data:", error)
    }
  }

   const loginAndFetch = async () => {
    try {
      const response = await axios.post("http://127.0.0.1:8000/login",
      {
        username: username,
        password: password
      }
    )
     console.log("Login:", response.data)

     setUserPendingTask(response.data.UserPendingTask)
setUserRole(response.data.UserRole)
setUserStatus(response.data.UserStatus)

    } catch (error) {
      console.error("Error:", error)
    }
  }

  return (
    <>
      <section id="center">
        <div className="hero">
          <img src={heroImg} className="base" width="170" height="179" alt="" />
          <img src={reactLogo} className="framework" alt="React logo" />
          <img src={viteLogo} className="vite" alt="Vite logo" />
        </div>

        <button onClick={fetchProducts}>My API Connect</button>
        <button onClick={fetchDummyProducts}>dummyapi json Connect</button>
        <button onClick={loginAndFetch}>Login</button>

            <h3>User Profile</h3>
            <br></br>User Status : {UserStatus}
            <br></br>User Role : {UserRole}
            <br></br>UserPendingTask : {UserPendingTask}

        <ul>
          {products.map((p, index) => (
            <li key={index}>
              {p.name || p.title} - ₹{p.price}
            </li>
          ))}
        </ul>
      </section>
    </>
  )
}

export default App