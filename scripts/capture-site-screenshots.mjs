import { spawn } from "node:child_process";
import { mkdir, writeFile } from "node:fs/promises";
import path from "node:path";
import process from "node:process";
import { chromium } from "playwright";

const PORT = Number(process.env.SCREENSHOT_PORT || 3002);
const BASE_URL = `http://127.0.0.1:${PORT}`;
const ROOT = process.cwd();
const OUTPUT_DIR = path.join(ROOT, "site-screenshots");

const session = {
  accessToken: "test-access-token",
  refreshToken: "test-refresh-token",
  user: { id: "user-1", username: "tester" },
};

const nowDate = new Date().toISOString().slice(0, 10);
const nowIso = new Date().toISOString();

const pages = [
  { slug: "01-home", path: "/en/home", readyText: "Jump straight into the study task you need." },
  { slug: "02-library", path: "/en/library", readyText: "Library" },
  { slug: "03-create", path: "/en/create", readyText: "Create" },
  { slug: "04-focus", path: "/en/focus", readyText: "Focus mode" },
  { slug: "05-music", path: "/en/music", readyText: "Playlist and upload library" },
  { slug: "06-ambient", path: "/en/ambient", readyText: "Natural sounds lab" },
  { slug: "07-games", path: "/en/games", readyText: "Quick Break Arcade" },
  { slug: "08-gauntlet", path: "/en/gauntlet", readyText: "Exam Simulation" },
  { slug: "09-arena", path: "/en/arena", readyText: "Arena" },
  { slug: "10-leaderboard", path: "/en/leaderboard", readyText: "Leaderboard" },
  { slug: "11-profile", path: "/en/profile", readyText: "Profile & Stats" },
  { slug: "12-tutorial", path: "/en/tutorial", readyText: "How to Dominate El 3awatleya" },
  { slug: "13-settings", path: "/en/settings", readyText: "Settings" },
  { slug: "14-api-setup", path: "/en/api-setup", readyText: "Awaken The Engine" },
  { slug: "15-planner-hub", path: "/en/planner", readyText: "Jarvis Planner Command Center" },
  { slug: "16-planner-workspace", path: "/en/planner/workspace-1", readyText: "Semester battle plan" },
  { slug: "17-pdf-reader", path: "/en/other-features/pdf-reader", readyText: "Interactive PDF Reader" },
  { slug: "18-login", path: "/en/auth/login", readyText: "Log in" },
  { slug: "19-register", path: "/en/auth/register", readyText: "Create your account" },
  { slug: "20-summary-reader", path: "/en/library/summaries/summary-1", readyText: "Study Summary" },
  { slug: "21-study-focus", path: "/en/study/deck-1/focus", readyText: "Mock Deck" },
  { slug: "22-arena-room", path: "/en/arena/room/room-1", readyText: "Mock Room" },
  { slug: "23-arena-live", path: "/en/arena/live/challenge-1", readyText: "Mock Challenge" },
];

function createDeckQuestions(count = 8) {
  return Array.from({ length: count }, (_, index) => ({
    id: `q-${index + 1}`,
    stem: `Question stem ${index + 1}`,
    options: [
      `Option A${index + 1}`,
      `Option B${index + 1}`,
      `Option C${index + 1}`,
      `Option D${index + 1}`,
      `Option E${index + 1}`,
    ],
    correct_index: 0,
    explanation: `Explanation ${index + 1}`,
    difficulty: index % 3 === 0 ? "hard" : index % 2 === 0 ? "moderate" : "easy",
    system: "Cardiology",
    subject: "Pharmacology",
    order_index: index,
    created_at: nowIso,
  }));
}

const mockDeck = {
  id: "deck-1",
  name: "Mock Deck",
  description: "Mock deck for screenshots",
  question_count: 8,
  avg_rating: 4.8,
  source_type: "manual",
  questions: createDeckQuestions(),
};

const mockSummary = {
  id: "summary-1",
  title: "Acute Inflammation",
  content_markdown:
    "## Acute Inflammation\n\nAcute inflammation is a rapid tissue response.\n\n### Key Point\n\n- Vasodilation\n- Increased permeability",
  adherence_level: 93,
  word_count: 120,
  created_at: nowIso,
};

const plannerDetail = {
  workspace: {
    id: "workspace-1",
    user_id: "user-1",
    title: "Semester battle plan",
    kind: "weekly_routine",
    browser_timezone: "UTC",
    status: "generated",
    comment_before_generation: "Put the hardest lectures after lunch.",
    comment_after_generation: null,
    created_at: nowIso,
    updated_at: nowIso,
  },
  availability_rules: [
    {
      id: "rule-1",
      kind: "date_override",
      date: nowDate,
      windows: [{ start_minute: 9 * 60, end_minute: 16 * 60 }],
    },
  ],
  calendar_events: [
    {
      id: "event-1",
      workspace_id: "workspace-1",
      title: "Hospital lab",
      kind: "class",
      date: nowDate,
      weekday: null,
      start_minute: 12 * 60,
      end_minute: 13 * 60,
      is_recurring: false,
      created_at: nowIso,
      updated_at: nowIso,
    },
  ],
  modules: [
    {
      id: "module-1",
      workspace_id: "workspace-1",
      title: "FPT",
      color_token: "cyan",
      exam_date: "2026-03-20",
      order_index: 0,
      created_at: nowIso,
      updated_at: nowIso,
    },
    {
      id: "module-2",
      workspace_id: "workspace-1",
      title: "INF",
      color_token: "emerald",
      exam_date: null,
      order_index: 1,
      created_at: nowIso,
      updated_at: nowIso,
    },
  ],
  tasks: [
    {
      id: "task-1",
      workspace_id: "workspace-1",
      module_id: "module-1",
      title: "Adrenergic receptors",
      kind: "lecture",
      status: "planned",
      difficulty: "hard",
      slide_count: 42,
      manual_duration_minutes: null,
      question_count: null,
      source_origin: "manual",
      extracted_source_text: null,
      notes: null,
      asset_href: null,
      is_atomic: true,
      order_index: 0,
      created_at: nowIso,
      updated_at: nowIso,
    },
    {
      id: "task-2",
      workspace_id: "workspace-1",
      module_id: "module-2",
      title: "Practice block",
      kind: "practice",
      status: "planned",
      difficulty: "moderate",
      slide_count: null,
      manual_duration_minutes: 45,
      question_count: null,
      source_origin: "manual",
      extracted_source_text: null,
      notes: null,
      asset_href: null,
      is_atomic: true,
      order_index: 1,
      created_at: nowIso,
      updated_at: nowIso,
    },
  ],
  schedule_entries: [
    {
      id: "entry-1",
      workspace_id: "workspace-1",
      task_id: "task-1",
      module_id: "module-1",
      kind: "lecture",
      title: "Adrenergic receptors",
      date: nowDate,
      start_at: new Date(new Date().setHours(10, 0, 0, 0)).toISOString(),
      end_at: new Date(new Date().setHours(12, 0, 0, 0)).toISOString(),
      status: "planned",
      is_locked: false,
      created_at: nowIso,
      updated_at: nowIso,
    },
    {
      id: "entry-2",
      workspace_id: "workspace-1",
      task_id: "task-2",
      module_id: "module-2",
      kind: "practice",
      title: "Practice block",
      date: nowDate,
      start_at: new Date(new Date().setHours(14, 0, 0, 0)).toISOString(),
      end_at: new Date(new Date().setHours(14, 45, 0, 0)).toISOString(),
      status: "done",
      is_locked: true,
      created_at: nowIso,
      updated_at: nowIso,
    },
  ],
};

const mockRoom = {
  id: "room-1",
  code: "MOCK1",
  host_id: "user-1",
  host_username: "tester",
  deck_id: "deck-1",
  deck_name: "Mock Room",
  question_count: 5,
  time_per_q_secs: 30,
  status: "lobby",
  created_at: nowIso,
  started_at: null,
  completed_at: null,
  participant_count: 2,
  submitted_count: 0,
  participants: [
    {
      user_id: "user-1",
      username: "tester",
      full_name: "Test User",
      avatar_url: null,
      joined_at: nowIso,
      submitted: false,
      run: null,
    },
  ],
  is_host: true,
  is_participant: true,
  my_run: null,
  runs: [],
};

const mockChallenge = {
  id: "challenge-1",
  sender_id: "user-2",
  receiver_id: "user-1",
  deck_id: "deck-1",
  question_count: 5,
  time_per_q_secs: 30,
  sender_score_pct: 82,
  receiver_score: null,
  winner_id: null,
  status: "accepted",
  expires_at: null,
  created_at: nowIso,
  completed_at: null,
  sender_submitted: true,
  receiver_submitted: false,
  viewer_has_submitted: false,
  viewer_score: null,
  opponent_score: 82,
  is_sender: false,
  is_receiver: true,
  sender: { id: "user-2", username: "opponent", full_name: "Opponent", avatar_url: null },
  receiver: { id: "user-1", username: "tester", full_name: "Test User", avatar_url: null },
  opponent: { id: "user-2", username: "opponent", full_name: "Opponent", avatar_url: null },
  deck: { id: "deck-1", name: "Mock Challenge" },
  join_pin: "1234",
};

async function waitForServer(url, timeoutMs = 120000) {
  const startedAt = Date.now();
  while (Date.now() - startedAt < timeoutMs) {
    try {
      const response = await fetch(url);
      if (response.ok || response.status < 500) {
        return;
      }
    } catch {}
    await new Promise((resolve) => setTimeout(resolve, 1000));
  }
  throw new Error(`Timed out waiting for ${url}`);
}

function startServer() {
  const server =
    process.platform === "win32"
      ? spawn("cmd.exe", ["/c", `npx next start -p ${PORT}`], {
          cwd: ROOT,
          env: { ...process.env, FORCE_COLOR: "0" },
          stdio: "ignore",
        })
      : spawn("npx", ["next", "start", "-p", String(PORT)], {
          cwd: ROOT,
          env: { ...process.env, FORCE_COLOR: "0" },
          stdio: "ignore",
        });
  return server;
}

function buildJsonResponse(route, body) {
  return route.fulfill({
    status: 200,
    contentType: "application/json",
    body: JSON.stringify(body),
  });
}

async function installMocks(page) {
  await page.context().addInitScript((storedSession) => {
    localStorage.setItem("el3awatleya_onboarding_done_v1", "1");
    localStorage.setItem("el3awatleya_session", JSON.stringify(storedSession));
  }, session);

  await page.route("https://api.open-meteo.com/**", async (route) =>
    buildJsonResponse(route, { current_weather: { temperature: 27, weathercode: 1 } }),
  );
  await page.route("https://api.aladhan.com/**", async (route) =>
    buildJsonResponse(route, {
      data: {
        timings: {
          Fajr: "04:45",
          Sunrise: "06:12",
          Dhuhr: "12:01",
          Asr: "15:23",
          Maghrib: "17:50",
          Isha: "19:15",
        },
      },
    }),
  );

  await page.route("**/api/**", async (route) => {
    const url = new URL(route.request().url());
    const path = url.pathname.replace(/^\/api/, "");

    if (path === "/users/me") {
      return buildJsonResponse(route, {
        user: {
          id: "user-1",
          email: "tester@example.com",
          full_name: "Test User",
          username: "tester",
          analytics_consent: true,
          marketing_consent: false,
          daily_goal_mins: 60,
          reminder_time: "20:00",
          notifications_on: true,
        },
        ranking: {
          total_xp: 3200,
          weekly_xp: 240,
          current_rank: "intern",
          el3awatleya_score: 87,
          global_position: 5,
          streak_days: 12,
          best_streak: 23,
        },
        ai_key_status: {
          configured: true,
          validated: true,
          provider: "groq",
          model_id: "llama-3.1-8b-instant",
          fingerprint: "mock-key",
          updated_at: nowIso,
        },
      });
    }

    if (path === "/users/me/stats") {
      return buildJsonResponse(route, {
        today: { total_questions: 40, correct_answers: 31, xp_earned: 96 },
        weekly: { xp: 240 },
        all_time: { total_questions: 860, total_xp: 3200, accuracy: 78.5 },
        streaks: { current: 12, best: 23 },
      });
    }

    if (path === "/users/me/heatmap") {
      return buildJsonResponse(route, {
        heatmap_data: [
          {
            system: "Cardiology",
            subject: "Pharmacology",
            total_attempted: 40,
            total_correct: 31,
            accuracy_pct: 77.5,
            updated_at: nowIso,
          },
        ],
        weak_areas: [],
      });
    }

    if (path === "/users/me/summaries") {
      return buildJsonResponse(route, { summaries: [mockSummary] });
    }

    if (path === "/users/me/summaries/summary-1") {
      return buildJsonResponse(route, { summary: mockSummary });
    }

    if (path === "/users/me/ai-key/validate") {
      return buildJsonResponse(route, {
        valid: true,
        model: "llama-3.1-8b-instant",
        modelName: "Llama 3.1 8B",
        provider: "groq",
      });
    }

    if (path === "/users/me/ai-key") {
      return buildJsonResponse(route, { success: true });
    }

    if (path === "/decks?type=created" || (path === "/decks" && url.searchParams.get("type") === "created")) {
      return buildJsonResponse(route, { decks: [mockDeck] });
    }

    if (path === "/decks/deck-1") {
      return buildJsonResponse(route, { deck: mockDeck, questions: mockDeck.questions });
    }

    if (path === "/questions/review-queue") {
      return buildJsonResponse(route, {
        questions: [
          {
            id: "q-1",
            deck_id: "deck-1",
            deck_name: "Mock Deck",
            deck_source_type: "manual",
            order_index: 0,
            stem: "Question stem 1",
            options: mockDeck.questions[0].options,
            correct_index: 0,
            explanation: "Explanation 1",
            difficulty: "hard",
            flagged: false,
            wrong_attempts: 1,
            reasons: ["Due now"],
            modes: ["review"],
            srs_box_level: 2,
            srs_interval_days: 2,
            srs_next_review_date: nowDate,
            srs_due_in_days: 0,
            srs_is_due: true,
            srs_times_seen: 3,
            srs_last_seen: nowIso,
          },
        ],
      });
    }

    if (path === "/friends/requests") {
      return buildJsonResponse(route, { requests: [] });
    }

    if (path.startsWith("/friends/")) {
      return buildJsonResponse(route, { success: true });
    }

    if (path === "/arena/leaderboard") {
      return buildJsonResponse(route, {
        rankings: [
          {
            user_id: "user-1",
            username: "tester",
            full_name: "Test User",
            avatar_url: null,
            total_xp: 3200,
            weekly_xp: 240,
            el3awatleya_score: 87,
            position: 1,
          },
        ],
        user_position: 1,
        stats: { total_players: 1, average_score: 87, average_weekly_xp: 240 },
      });
    }

    if (path === "/arena/rooms") {
      return buildJsonResponse(route, { rooms: [mockRoom] });
    }

    if (path === "/arena/rooms/room-1/play") {
      return buildJsonResponse(route, {
        room: mockRoom,
        can_play: true,
        play_locked_reason: null,
        questions: mockDeck.questions.slice(0, 5).map(({ id, stem, options }) => ({ id, stem, options })),
      });
    }

    if (path.startsWith("/arena/rooms/room-1")) {
      return buildJsonResponse(route, { room: mockRoom, success: true });
    }

    if (path === "/arena/challenges/challenge-1/play") {
      return buildJsonResponse(route, {
        challenge: mockChallenge,
        questions: mockDeck.questions.slice(0, 5).map(({ id, stem, options }) => ({ id, stem, options })),
        play_locked_reason: null,
      });
    }

    if (path.startsWith("/arena/challenges/challenge-1")) {
      return buildJsonResponse(route, { challenge: mockChallenge, success: true });
    }

    if (path === "/planner/workspaces") {
      return buildJsonResponse(route, {
        workspaces: [
          {
            id: "workspace-1",
            title: "Semester battle plan",
            kind: "weekly_routine",
            status: "generated",
            updated_at: nowIso,
            module_count: plannerDetail.modules.length,
            task_count: plannerDetail.tasks.length,
            entry_count: plannerDetail.schedule_entries.length,
            is_ready: true,
          },
        ],
      });
    }

    if (path === "/planner/workspaces/workspace-1") {
      return buildJsonResponse(route, plannerDetail);
    }

    if (path.startsWith("/planner/")) {
      return buildJsonResponse(route, { success: true, entry: plannerDetail.schedule_entries[0], entries: plannerDetail.schedule_entries });
    }

    if (path === "/questions/attempt" || path.includes("/flag") || path.startsWith("/timers/")) {
      return buildJsonResponse(route, { success: true, session: null, recorded: true });
    }

    if (path === "/map/search" || path === "/map/nearby") {
      return buildJsonResponse(route, { places: [] });
    }

    return buildJsonResponse(route, { success: true });
  });
}

async function capturePage(page, item) {
  await page.goto(`${BASE_URL}${item.path}`, {
    waitUntil: "domcontentloaded",
    timeout: 120000,
  });
  await page.waitForTimeout(2000);
  if (item.readyText) {
    try {
      await page.getByText(item.readyText, { exact: false }).first().waitFor({ timeout: 8000 });
    } catch {}
  }
  await page.screenshot({
    path: path.join(OUTPUT_DIR, `${item.slug}.png`),
    fullPage: true,
  });
}

async function main() {
  await mkdir(OUTPUT_DIR, { recursive: true });
  const server = startServer();
  const startAt = Number(process.env.START_AT || 1);
  const endAt = Number(process.env.END_AT || pages.length);

  try {
    await waitForServer(`${BASE_URL}/en/home`);

    const browser = await chromium.launch();
    const context = await browser.newContext({
      viewport: { width: 1440, height: 900 },
      deviceScaleFactor: 2,
    });
    const page = await context.newPage();
    await installMocks(page);

    const manifest = [];
    for (const item of pages.slice(startAt - 1, endAt)) {
      console.log(`Capturing ${item.path}`);
      await capturePage(page, item);
      manifest.push({
        slug: item.slug,
        path: item.path,
        file: `${item.slug}.png`,
      });
    }

    await writeFile(
      path.join(OUTPUT_DIR, "manifest.json"),
      JSON.stringify({ generatedAt: new Date().toISOString(), baseUrl: BASE_URL, pages: manifest }, null, 2),
      "utf8",
    );

    await browser.close();
  } finally {
    server.kill("SIGTERM");
  }
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
