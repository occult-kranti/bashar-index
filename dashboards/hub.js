(() => {
  'use strict';
  // The full-archive strip is a dated snapshot written in index.html; current counts are on the live collection dashboard.
  // The earlier-corpus line reads the published latest-20 collection record (et-channelers/pipeline/collection_state.py),
  // not a live process. Its static text holds the same record's counts for readers whose scripts do not run.
  const text = (id, value) => { const el = document.getElementById(id); if (el) el.textContent = value; };
  const whole = value => Number.isInteger(value) && value >= 0;
  const number = value => whole(value) ? value.toLocaleString('en-US') : '—';
  const utc = (value, options) => { const stamp = new Date(value); return Number.isNaN(stamp.valueOf()) ? 'date unavailable' : stamp.toLocaleString('en-GB', {timeZone: 'UTC', ...options}); };
  const day = value => utc(value, {day: 'numeric', month: 'short', year: 'numeric'});
  const clock = value => utc(value, {hour: '2-digit', minute: '2-digit', hourCycle: 'h23'}) + ' UTC';
  fetch('../et-channelers/plan/collection_state.json', {cache: 'no-cache'})
    .then(response => { if (!response.ok) throw new Error('Record unavailable'); return response.json(); })
    .then(data => {
      const selection = data.selection || {}, downloads = data.downloads || {}, run = data.transcription || {};
      if (data.schema_version !== 1 || data.scope !== 'latest20_collection_state' || downloads.state !== 'closed'
          || ![selection.recordings, selection.creators, downloads.archived_with_verified_audio, downloads.final_failures].every(whole)
          || downloads.archived_with_verified_audio + downloads.final_failures !== selection.recordings) throw new Error('Unexpected record');
      const finished = run.state === 'finished' && whole(run.audio_files_transcribed) && whole(run.audio_files);
      text('run-date', 'Latest-20 downloads closed by the owner ' + day(downloads.closed_at_utc)
        + ' · ' + number(downloads.archived_with_verified_audio) + ' of ' + number(selection.recordings) + ' recordings from '
        + number(selection.creators) + ' channels archived with verified audio · ' + number(downloads.final_failures) + ' final failures, not retried'
        + (finished ? ' · transcription finished ' + day(run.finished_at_utc) + ', ' + clock(run.finished_at_utc) + ': '
          + number(run.audio_files_transcribed) + ' of ' + number(run.audio_files) + ' audio files'
          + (Number.isFinite(run.hours_transcribed) ? ', ' + run.hours_transcribed.toFixed(1) + ' hours' : '') : '') + '.');
    }).catch(() => text('run-date', 'The latest-20 collection record is unavailable. Open the collection dashboard for its dated tables.'));
})();
