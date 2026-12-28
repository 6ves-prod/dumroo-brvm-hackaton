// The final tree, exported from the trained model. Numbers are compared as 32-bit, like the real model.
const TREE = {"factor": "strength", "limit": -0.04661242850124836, "text": "Is Sonatel at least 4.7 points behind the market?", "yes": {"factor": "index_trend", "limit": 0.011506872717291117, "text": "Is the index at most 1.2% above its 200-day average?", "yes": {"answer": "buy"}, "no": {"answer": "buy"}}, "no": {"factor": "volume", "limit": 0.06524717807769775, "text": "Is the 20-day rise on busy volume 6.5% or less?", "yes": {"factor": "index_trend", "limit": -0.10486714541912079, "text": "Is the index at least 10.5% below its 200-day average?", "yes": {"factor": "dividend_season", "limit": 10.5, "text": "Is the month January to October?", "yes": {"answer": "wait"}, "no": {"answer": "sell"}}, "no": {"factor": "strength", "limit": 0.09014010056853294, "text": "Is Sonatel no more than 9.0 points ahead of the market?", "yes": {"answer": "buy"}, "no": {"answer": "wait"}}}, "no": {"answer": "sell"}}};
const SHAPES = { buy: "M10 2 19 18H1Z", wait: "M1 7h18v6H1Z", sell: "M10 18 1 2h18Z" };
function classify(day) {
  let node = TREE; const path = [];
  while (node.factor) {
    const yes = Math.fround(day[node.factor]) <= node.limit;
    path.push([node, yes]);
    node = yes ? node.yes : node.no;
  }
  return { answer: node.answer, path };
}
if (typeof document !== "undefined") {
  const form = document.getElementById("try"), out = document.getElementById("answer");
  const scale = { strength: 100, volume: 100, index_trend: 100, dividend_season: 1 };
  const show = () => {
    if (!form.checkValidity()) { out.textContent = "Fill in every measure (month from 1 to 12)."; return; }
    const day = {};
    for (const name in scale) day[name] = form.elements[name].valueAsNumber / scale[name];
    const { answer, path } = classify(day);
    out.className = answer;
    document.querySelectorAll(".tree .on").forEach(e => e.classList.remove("on"));
    let place = document.querySelector(".tree");
    for (const [, yes] of path) {
      place.querySelector(":scope > .q").classList.add("on");
      place = place.querySelector(":scope > ul").children[yes ? 0 : 1];
      place.classList.add("on");
    }
    place.querySelector(":scope > .leaf").classList.add("on");
    out.replaceChildren();
    const title = document.createElement("b");
    const shape = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    shape.setAttribute("viewBox", "0 0 20 20");
    shape.setAttribute("class", "s");
    shape.setAttribute("aria-hidden", "true");
    const mark = document.createElementNS("http://www.w3.org/2000/svg", "path");
    mark.setAttribute("d", SHAPES[answer]);
    shape.append(mark);
    title.append(shape, "The tree says: " + answer.toUpperCase());
    out.append(title);
    const list = document.createElement("ol");
    for (const [node, yes] of path) {
      const item = document.createElement("li");
      item.textContent = node.text + " " + (yes ? "Yes" : "No");
      list.append(item);
    }
    out.append(list);
  };
  form.addEventListener("input", show); form.addEventListener("submit", e => e.preventDefault()); show();
}
if (typeof module !== "undefined") module.exports = { classify };
