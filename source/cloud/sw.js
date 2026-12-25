/* phone का notification: app बंद हो तब भी यही जगता है */
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('push',e=>{let d={};try{const x=e.data.json();d=x.data||x}catch{}
 e.waitUntil(self.registration.showNotification(d.t||'प्राची टास्क',{body:d.b||'नया काम देखो',icon:'/icon.png',badge:'/badge.png',tag:d.g||undefined,vibrate:[200,100,200],data:{}}))});
self.addEventListener('notificationclick',e=>{e.notification.close();e.waitUntil(self.clients.matchAll({type:'window',includeUncontrolled:true}).then(c=>c[0]?c[0].focus():self.clients.openWindow('/')))});
