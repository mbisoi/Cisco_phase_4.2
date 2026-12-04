function EventHandling() {
  const handleClick = () => {
    alert("Welcome to React");
  };

  const showEmployee = (name) => {
    alert("Employee Name: " + name);
  };

  return (
    <div>
      <h1>Event Handling</h1>
      <button onClick={handleClick}>Click Me</button>
      <button onClick={() => showEmployee("Rahul")}>Show Employee</button>
    </div>
  );
}

export default EventHandling;
