const path = require("path");
const { execSync } = require("child_process");

const ROOT = path.resolve(__dirname, "..");
const AUDIO_WAV = path.join(ROOT, "shared", "audio_30s.wav");
const OUTPUTS = path.join(ROOT, "outputs");

const JOBS = [
  { id: "Combo01", outName: "01_Polyglot_Python_Remotion_KaTeX_D3_30s.mp4" },
  { id: "Combo02", outName: "02_Polyglot_Python_Remotion_ThreeJS_Shaders_30s.mp4" },
  { id: "Combo04", outName: "04_Polyglot_Python_GSAP_D3_Playwright_30s.mp4" },
];

for (const job of JOBS) {
  const silentMp4 = path.join(__dirname, `silent_${job.id}.mp4`);
  const finalMp4 = path.join(OUTPUTS, job.outName);

  console.log(`\n[Remotion] Rendering ${job.id} -> ${silentMp4}...`);
  const t0 = Date.now();
  execSync(
    `npx remotion render src/index.tsx ${job.id} "${silentMp4}" --codec=h264 --crf=18 --concurrency=6 --image-format=jpeg --jpeg-quality=92`,
    { stdio: "inherit", cwd: __dirname }
  );

  console.log(`[FFmpeg] Muxing 30s audio -> ${finalMp4}...`);
  execSync(
    `ffmpeg -y -i "${silentMp4}" -i "${AUDIO_WAV}" -c:v copy -c:a aac -b:a 320k -shortest "${finalMp4}"`,
    { stdio: "inherit" }
  );
  const elapsed = ((Date.now() - t0) / 1000).toFixed(1);
  console.log(`[SUCCESS] ${job.outName} completed in ${elapsed}s!`);
}
