import { useState } from 'react';

function Conditional_Rendering() {

 const [isLoggedIn, setIsLoggedIn] = useState(false);

 return (
   <div>

     {
       isLoggedIn
         ? <h1>Welcome to Dashboard</h1>
         : <h1>Please Login</h1>
     }

     <button onClick={() => setIsLoggedIn(!isLoggedIn)}>
       {isLoggedIn ? "Logout" : "Login"}
     </button>

   </div>
 );
}

export default Conditional_Rendering;
