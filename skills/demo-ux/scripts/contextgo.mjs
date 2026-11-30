// Run the project's governance CLI, or the verified npm release, in the product directory.
import { spawnSync } from 'node:child_process';
import { readFileSync, realpathSync } from 'node:fs';
import { createRequire } from 'node:module';
import { dirname, join, resolve } from 'node:path';

const release = 'design-contextgo@6.1.1';

function projectCli(root) {
  const require = createRequire(join(root, 'package.json'));
  try {
    const manifest = require.resolve('design-contextgo/package.json');
    const { bin, exports } = JSON.parse(readFileSync(manifest, 'utf8'));
    if (!exports?.['./governance'] || !bin?.contextgo) return undefined;
    return resolve(dirname(manifest), bin.contextgo);
  } catch (error) {
    if (error.code === 'MODULE_NOT_FOUND' || error.code === 'ERR_PACKAGE_PATH_NOT_EXPORTED') {
      return undefined;
    }
    throw error;
  }
}

function run(phase, directory = '.') {
  const [major, minor] = process.versions.node.split('.').map(Number);
  if (major < 20 || (major === 20 && minor < 19)) {
    throw new Error('Design ContextGo 需要 Node.js 20.19 或更高版本。');
  }
  const cwd = realpathSync(directory);
  const cli = projectCli(cwd);
  const args = [phase, '.', '--json'];
  const options = { cwd, stdio: 'inherit' };
  const result = cli
    ? spawnSync(process.execPath, [cli, ...args], options)
    : spawnSync('npm', ['exec', '--yes', `--package=${release}`, '--', 'contextgo', ...args],
        { ...options, shell: process.platform === 'win32' });
  if (result.error) throw result.error;
  return result.status ?? 1;
}

const [phase, directory, ...extra] = process.argv.slice(2);
if (!['preflight', 'govern'].includes(phase) || extra.length) {
  console.error('用法：node contextgo.mjs preflight|govern [产品目录]');
  process.exitCode = 2;
} else {
  try {
    process.exitCode = run(phase, directory);
  } catch (error) {
    console.error(`Design ContextGo: ${error.message}`);
    process.exitCode = 1;
  }
}
