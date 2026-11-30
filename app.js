const feed = document.querySelector("#feed");
const copyStatus = document.querySelector("#copy-status");

document.querySelector("#copy").addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(feed.value);
    copyStatus.textContent = "Đã sao chép link đăng ký.";
  } catch {
    feed.focus();
    feed.select();
    copyStatus.textContent = "Link đã được chọn. Hãy dùng lệnh sao chép trên thiết bị.";
  }
});

const schedule = document.querySelector("#route");
const filters = document.querySelector("#filters");
const scheduleStatus = document.querySelector("#schedule-status");
const number = new Intl.NumberFormat("vi-VN");
const resultLabels = {
  stage_winner: "Thắng chặng",
  yellow_jersey: "Áo vàng",
  green_jersey: "Áo xanh",
  polka_dot_jersey: "Áo chấm bi",
  white_jersey: "Áo trắng",
  team_classification_leader: "Đội dẫn đầu",
};

function add(parent, tag, text, className) {
  const item = document.createElement(tag);
  item.textContent = text;
  if (className) item.className = className;
  parent.append(item);
  return item;
}

function stageElement(row) {
  const stage = document.createElement("details");
  stage.className = "stage";
  const rest = row.stage === "-";
  const summary = add(stage, "summary", "");
  const [, month, day] = row.date_iso.split("-");
  add(summary, "span", `${day}/${month} · ${rest ? "Nghỉ" : "Chặng " + row.stage}`, "stage-day");
  add(summary, "span", row.route.replace(" > ", " → "), "stage-route");
  add(summary, "span", row.distance, "stage-distance");
  const info = add(stage, "div", "", "stage-info");
  const elevation = row.elevation_gain_m ? ` · D+ ${number.format(row.elevation_gain_m)} m` : "";
  add(info, "p", row.terrain_type_vi + elevation);
  for (const [key, label] of Object.entries(resultLabels)) {
    if (row[key]) add(info, "p", `${label}: ${row[key]}`);
  }
  add(info, "a", rest ? "Lộ trình ASO" : "Chi tiết chặng từ ASO").href = row.detail;
  if (row.image_url) add(info, "a", "Ảnh bình đồ").href = row.image_url;
  return stage;
}

async function showSchedule() {
  try {
    const response = await fetch("tour-de-france-2027.json");
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const rows = await response.json();
    const entries = rows.map((row) => [row.type, stageElement(row)]);
    schedule.replaceChildren(...entries.map(([, stage]) => stage));
    filters.hidden = false;
    filters.addEventListener("click", (event) => {
      const button = event.target.closest("button[data-type]");
      if (!button) return;
      const selected = button.dataset.type;
      for (const filter of filters.querySelectorAll("button")) {
        filter.setAttribute("aria-pressed", String(filter === button));
      }
      let visible = 0;
      for (const [type, stage] of entries) {
        stage.hidden = selected !== "all" && selected !== type;
        if (!stage.hidden) visible++;
      }
      scheduleStatus.hidden = false;
      scheduleStatus.textContent = `Đang hiển thị ${visible} sự kiện.`;
    });
  } catch {
    scheduleStatus.hidden = false;
    scheduleStatus.textContent = "Không tải được dữ liệu chặng. Bạn có thể dùng lịch ICS hoặc mở lộ trình ASO bên dưới.";
  }
}

showSchedule();
