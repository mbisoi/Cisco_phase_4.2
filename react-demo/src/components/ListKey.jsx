function ListKey() {

  const employees = [
    { id: 101, name: "Rahul", salary: 50000 },
    { id: 102, name: "Amit", salary: 75000 },
    { id: 103, name: "Priya", salary: 85000 }
  ];

  return (
    <div>
      <h1>Employee List</h1>

      <table border="1">
        <thead>
          <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Salary</th>
          </tr>
        </thead>

        <tbody>
          {employees.map(emp => (
            <tr key={emp.id}>
              <td>{emp.id}</td>
              <td>{emp.name}</td>
              <td>{emp.salary}</td>
            </tr>
          ))}
        </tbody>

      </table>
    </div>
  );
}

export default ListKey;
