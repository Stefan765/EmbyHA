/**
 * EmbyHA Cards - Main Entry Point
 * 
 * This file exports all EmbyHA cards for Home Assistant.
 * Add new card imports here as they are created.
 */

// Safe Custom Elements registration guard (prevents duplicate define() errors on SPA reload)
import './shared/safe-custom-elements';

// Library Card - Display media from Emby
import './cards/embyha-library-card';

// Now Playing Card - Display active playback
import './cards/embyha-now-playing-card';

// Browser media player seek polyfill (fixes HA 2026.9 disabled slider bug)
import './components/embyha-seek-polyfill';

// Future cards:
// import './cards/embyha-remote-card';
// import './cards/embyha-statistics-card';

