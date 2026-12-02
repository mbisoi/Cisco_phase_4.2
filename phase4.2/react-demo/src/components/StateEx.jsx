import { useState } from 'react';

function StateEx() {

 const [count, setCount] = useState(0);

 return (
   <div>
     <h1>Counter Application</h1>

     <h2>Count: {count}</h2>

     <button onClick={() => setCount(c => c + 1)}>
       Increment
     </button>

     <button onClick={() => setCount(c => c - 1)}>
       Decrement
     </button>

     <button onClick={() => setCount(0)}>
       Reset
     </button>

   </div>
 );
}

export default StateEx;
