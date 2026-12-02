import { useState } from 'react';
import Child from './Child';

function Parent() {
  const [message, setMessage] = useState("");

  const receiveData = (data) => {
    setMessage(data);
  };

  return (
    <div>
      <h1>Parent Component</h1>
      <Child sendData={receiveData} />
      <h2>{message}</h2>
    </div>
  );
}

export default Parent;
