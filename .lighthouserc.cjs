module.exports = {
  ci: {
    collect: {
      startServerCommand: "npm run preview -- --host 127.0.0.1 --port 4173 --strictPort",
      startServerReadyPattern: "Local:",
      url: ["http://127.0.0.1:4173/ingresar"],
      numberOfRuns: 3,
      settings: { onlyCategories: ["performance", "accessibility", "best-practices"] },
    },
    assert: { assertions: {
      "categories:performance": ["error", { minScore: 0.8 }],
      "categories:accessibility": ["error", { minScore: 1 }],
    } },
    upload: { target: "filesystem", outputDir: ".lighthouseci/reports" },
  },
};
