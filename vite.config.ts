import { defineConfig } from 'vite';
import { resolve, dirname } from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

export default defineConfig({
    build: {
        outDir: 'custom_components/embyha/www',
        lib: {
            entry: resolve(__dirname, 'src/index.ts'),
            name: 'EmbyHA',
            fileName: 'embyha',
            formats: ['es'],
        },
        rollupOptions: {
            output: {
                entryFileNames: 'embyha-cards.js',
            },
        },
        target: 'es2021',
        minify: true,
        sourcemap: true,
    },
});

