const BASE = import.meta.env.BASE_URL.replace(/\/$/, '');

/** Prefix a site-absolute path ("/files/x.png") with the deploy base path. */
export const url = (path: string) => BASE + (path.startsWith('/') ? path : '/' + path);

/** A tag's section on the Tags page. */
export const tagHref = (tag: string) => url(`/pages/tags/#${encodeURIComponent(tag.replace(/ /g, '_'))}`);
