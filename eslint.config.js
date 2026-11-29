import tseslint from "typescript-eslint";

export default tseslint.config({
  files: ["src/**/*.{ts,tsx}"],
  languageOptions: { parser: tseslint.parser, parserOptions: { ecmaFeatures: { jsx: true } } },
  plugins: { "@typescript-eslint": tseslint.plugin },
  rules: {
    "no-debugger": "error",
    "no-dupe-args": "error",
    "no-constant-condition": "error",
    "no-unsafe-finally": "error",
    "@typescript-eslint/no-unused-vars": ["error", { argsIgnorePattern: "^_", varsIgnorePattern: "^_" }],
  },
});
