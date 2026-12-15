import { defineConfig } from 'vitest/config';
import fs from 'fs';
import { createRequire } from 'module';
import path from 'path';
import { pathToFileURL } from 'url';
import packageJson from './package.json' with { type: 'json' };

// Volto is checked out in frontend/core; the image copies this package next
// to the core folder of the image, one level above.
const voltoDir = [
  path.resolve(__dirname, '../../frontend/core/packages/volto'),
  path.resolve(__dirname, '../../core/packages/volto'),
].find((dir) => fs.existsSync(dir));

// The add-on sits outside the app, so its own folder has no node_modules:
// resolve Volto and the add-ons from the app folder, which has them.
const appDir = path.resolve(voltoDir, '../../..');
const require = createRequire(path.join(appDir, 'package.json'));

const { default: voltoVitestConfig } = await import(
  pathToFileURL(path.join(voltoDir, 'vitest.config.mjs')).href
);

// Volto declares its tests as `projects` rooted at its own folder, and each
// project starts its own Vite server, so the add-on tests run outside them.
// Reuse the settings of the `volto` project (jsdom, setup files) instead.
const voltoProject = voltoVitestConfig.test.projects.find(
  (project) => project.test.name === 'volto',
);
const { name, root, ...voltoTest } = voltoProject.test;

// Volto resolves add-on imports (`<add-on>/components/...`) to the add-on
// `src` folder through webpack aliases. Vitest needs the same mapping.
const addonSrc = (addon) =>
  path.join(path.dirname(require.resolve(`${addon}/package.json`)), 'src');

const aliases = {
  ...Object.fromEntries(
    packageJson.addons.map((addon) => [addon, addonSrc(addon)]),
  ),
  '@plone/volto': path.join(voltoDir, 'src'),
  '@portalbrasil/intranet': path.resolve(__dirname, './src'),
};

// Volto's webpack also looks up bare imports (`semantic-ui-react`,
// `react-redux`, ...) in Volto's own node_modules. pnpm does not expose them
// to this package, so fall back to resolving them from Volto, as webpack does.
const resolveFromVolto = {
  name: 'resolve-from-volto',
  enforce: 'pre',
  async resolveId(source, importer, options) {
    if (
      !importer ||
      source.startsWith('.') ||
      source.startsWith('\0') ||
      path.isAbsolute(source) ||
      importer.startsWith(voltoDir)
    ) {
      return null;
    }
    const resolved = await this.resolve(source, importer, {
      ...options,
      skipSelf: true,
    });
    if (resolved) {
      return resolved;
    }
    return this.resolve(source, path.join(voltoDir, 'package.json'), {
      ...options,
      skipSelf: true,
    });
  },
};

export default defineConfig({
  plugins: [resolveFromVolto, ...voltoProject.plugins],
  resolve: {
    alias: { ...voltoProject.resolve.alias, ...aliases },
  },
  // The setup files of Volto live in the app's core folder, outside this
  // package, and Vite serves files only from folders it may read.
  server: {
    fs: {
      allow: [appDir, __dirname],
    },
  },
  test: {
    ...voltoTest,
    include: ['src/**/*.test.{js,jsx,ts,tsx}'],
    snapshotFormat: voltoVitestConfig.test.snapshotFormat,
    css: voltoVitestConfig.test.css,
  },
});
