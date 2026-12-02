import { BrowserRouter, Routes, Route, NavLink } from 'react-router-dom'
import StateEx from './components/StateEx'
import ClassEmployee from './components/ClassEmployee'
import Props_using_destructuring from './components/Props_using_destructuring'
import './App.css'
import Registration from './components/Registration'
import Home from './components/Home'
import About from './components/About'
import Employee from './components/Employee'
import Conditional_Rendering from './components/Conditional_Rendering'
import ListKey from './components/ListKey'
import Props from './components/Props'
import EventHandling from './components/EventHandling'
import UseEffectEx from './components/UseEffectEx'
import EffectTimer from './components/EffectTimer'
import FetchUsers from './components/FetchUsers'
import AxiosUsers from './components/AxiosUsers'
import Parent from './components/Parent'

function App() {
  return (
    <BrowserRouter>
      <header className="app-header">
        <p className="app-kicker">React learning project</p>
        <h1>React Examples</h1>
        <p>Choose an example to explore.</p>
      </header>

      <nav className="app-nav" aria-label="Examples">
        <div className="nav-group">
          <span>Pages</span>
          <NavLink to="/" end>Home</NavLink>
          <NavLink to="/about">About</NavLink>
          <NavLink to="/employee">Employee</NavLink>
          <NavLink to="/registration">Registration</NavLink>
        </div>
        <div className="nav-group">
          <span>Components</span>
          <NavLink to="/class-employee">Class Employee</NavLink>
          <NavLink to="/props">Props</NavLink>
          <NavLink to="/destructuring">Destructuring</NavLink>
          <NavLink to="/counter">Counter</NavLink>
          <NavLink to="/conditional">Conditional Rendering</NavLink>
          <NavLink to="/employee-list">Employee List</NavLink>
          <NavLink to="/events">Events</NavLink>
          <NavLink to="/parent">Parent and Child</NavLink>
        </div>
        <div className="nav-group">
          <span>Effects and APIs</span>
          <NavLink to="/effect">useEffect</NavLink>
          <NavLink to="/timer">Timer</NavLink>
          <NavLink to="/fetch-users">Fetch Users</NavLink>
          <NavLink to="/axios-users">Axios Users</NavLink>
        </div>
      </nav>

      <main className="app-content">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/about" element={<About />} />
          <Route path="/employee" element={<Employee />} />
          <Route path="/registration" element={<Registration />} />
          <Route path="/class-employee" element={<ClassEmployee />} />
          <Route path="/props" element={
            <>
              <h1>Employee Details</h1>
              <Props id={101} name="Rahul" salary={50000} />
              <Props id={102} name="Amit" salary={75000} />
            </>
          } />
          <Route path="/destructuring" element={
            <>
              <h1>Props with Destructuring</h1>
              <Props_using_destructuring id={2} name="Jane Doe" salary={60000} />
            </>
          } />
          <Route path="/counter" element={<StateEx />} />
          <Route path="/conditional" element={<Conditional_Rendering />} />
          <Route path="/employee-list" element={<ListKey />} />
          <Route path="/events" element={<EventHandling />} />
          <Route path="/effect" element={<UseEffectEx />} />
          <Route path="/timer" element={<EffectTimer />} />
          <Route path="/fetch-users" element={<FetchUsers />} />
          <Route path="/axios-users" element={<AxiosUsers />} />
          <Route path="/parent" element={<Parent />} />
          <Route path="*" element={<h1>404 - Page Not Found</h1>} />
        </Routes>
      </main>
    </BrowserRouter>
  )
}

export default App
