import { useState, useCallback } from "react";
import { useNavigate } from "react-router-dom";

export type Step = 1 | 2 | 3 | 4;

export function useStepMachine() {
  const [step, setStep] = useState<Step>(1);
  const navigate = useNavigate();

  const goTo = useCallback((s: Step, path: string) => {
    setStep(s);
    navigate(path);
  }, [navigate]);

  return { step, goTo };
}
