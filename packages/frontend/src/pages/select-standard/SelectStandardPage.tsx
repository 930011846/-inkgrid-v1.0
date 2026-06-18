import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import StepIndicator from "@/components/StepIndicator";
import Button from "@/components/Button";
import { api, Standard } from "@/api/endpoints";
import StandardCard from "./StandardCard";

export default function SelectStandardPage() {
  const [standards, setStandards] = useState<Standard[]>([]);
  const [selected, setSelected] = useState<string>("");
  const navigate = useNavigate();

  useEffect(() => {
    api.getStandards().then((data) => {
      setStandards(data.standards);
      if (data.standards.length > 0) setSelected(data.standards[0].school);
    });
  }, []);

  return (
    <div>
      <StepIndicator current={1} />
      <h2 className="text-2xl font-serif font-bold text-ink mb-2">选择格式标准</h2>
      <p className="text-ink-muted mb-8">选择你的学校或国家标准，我们将按对应规则排版</p>
      <div className="space-y-3 mb-10">
        {standards.map((s) => (
          <StandardCard key={s.school} school={s.school} source={s.source} selected={selected === s.school} onClick={() => setSelected(s.school)} />
        ))}
      </div>
      <Button fullWidth onClick={() => navigate("/upload", { state: { standard: selected } })}>下一步</Button>
    </div>
  );
}
