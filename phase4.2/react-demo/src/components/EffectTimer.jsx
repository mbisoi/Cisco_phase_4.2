import { useState, useEffect } from 'react';

function EffectTimer() {
  const [seconds, setSeconds] = useState(0);

  useEffect(() => {
    const timer = setInterval(() => {
      setSeconds(s => s + 1);
    }, 1000);

    return () => clearInterval(timer);
  }, []);

  return <h1>Seconds: {seconds}</h1>;
}

export default EffectTimer;
