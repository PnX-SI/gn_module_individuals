import { existsSync } from 'node:fs';
import * as path from 'node:path';

export default {
  env: {
   apiEndpoint: process.env.API_ENDPOINT || 'http://127.0.0.1:8000/',
  },
  e2e: {
    baseUrl: 'http://127.0.0.1:4200',
    // Skip default support-file discovery; the hook points Cypress to GeoNature's support.
    supportFile: false, // Pas de surcharge
    fixturesFolder: false, // Pas de surcharge
    specPattern: 'cypress/e2e/**/*.spec.js',

    setupNodeEvents(_on: unknown, config: { projectRoot: string; supportFile: string | false }) {
      const geonatureFrontend = path.resolve(
        process.env.GEONATURE_FRONTEND || path.join(config.projectRoot, '../../geonature/frontend')
      );

      const supportFile = path.join(geonatureFrontend, 'cypress/support/e2e.js');

      if (!existsSync(supportFile)) {
        throw new Error('Set GEONATURE_FRONTEND to the path of geonature/frontend.');
      }

      config.supportFile = supportFile;
      return config;
    },
  },
};