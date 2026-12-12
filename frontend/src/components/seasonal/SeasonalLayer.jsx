import Winter from "./Winter";
import Autumn from "./Autumn";
import { useApiObject } from "../../utils/api.js";
import "./seasonal.css";

function SeasonalLayer() {
  const { data } = useApiObject("/site-content/");
  const season = data?.seasonal?.season;

  return (
    <>
      {season === "winter" && <Winter />}
      {season === "autumn" && <Autumn />}
    </>
  );
}

export default SeasonalLayer;
