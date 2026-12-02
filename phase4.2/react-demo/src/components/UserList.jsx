function UserList({ title, users, loading, error }) {
  if (loading) {
    return <h2>Loading...</h2>;
  }

  if (error) {
    return <h2 role="alert">{error}</h2>;
  }

  return (
    <div>
      <h1>{title}</h1>
      {users.map(user => (
        <div key={user.id}>
          <h3>{user.name}</h3>
          <p>{user.email}</p>
          <hr />
        </div>
      ))}
    </div>
  );
}

export default UserList;
