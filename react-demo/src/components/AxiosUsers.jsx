import { useEffect, useState } from 'react';
import axios from 'axios';
import UserList from './UserList';

function AxiosUsers() {
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    const controller = new AbortController();

    axios.get("https://jsonplaceholder.typicode.com/users", {
      signal: controller.signal
    })
      .then(response => setUsers(response.data))
      .catch(err => {
        if (!controller.signal.aborted) {
          setError(err.message);
        }
      })
      .finally(() => {
        if (!controller.signal.aborted) {
          setLoading(false);
        }
      });

    return () => controller.abort();
  }, []);

  return <UserList title="Users (Axios)" users={users} loading={loading} error={error} />;
}

export default AxiosUsers;
