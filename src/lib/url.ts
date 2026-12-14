const BASE = import.meta.env.BASE_URL.replace(/\/$/, '');

/** Prefix a site-absolute path ("/files/x.png") with the deploy base path. */
export const url = (path: string) => BASE + (path.startsWith('/') ? path : '/' + path);
