import { useState } from 'react';

function Registration() {

  const [name, setName] = useState("");
  const [salary, setSalary] = useState("");

  const handleSubmit = (event) => {

    event.preventDefault();

    alert(
      `Name: ${name}, Salary: ${salary}`
    );
  };

  return (
    <div>
      <h1>Employee Registration</h1>

      <form onSubmit={handleSubmit}>

        <input
          type="text"
          placeholder="Enter Name"
          value={name}
          onChange={e => setName(e.target.value)}
          required
        />

        <br /><br />

        <input
          type="number"
          placeholder="Enter Salary"
          value={salary}
          onChange={e => setSalary(e.target.value)}
          required
          min="0"
        />

        <br /><br />

        <button type="submit">
          Register
        </button>

      </form>

      <h3>Name: {name}</h3>
      <h3>Salary: {salary}</h3>

    </div>
  );
}

export default Registration;
