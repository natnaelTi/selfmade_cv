frappe.ui.form.on('CV Site Settings', {
    studio_artist: function(frm) {
        if (frm.doc.studio_artist) {
            frappe.call({
                method: 'selfmade_cv.selfmade_cv.doctype.cv_site_settings.cv_site_settings.get_artist_bio',
                args: {
                    artist_name: frm.doc.studio_artist
                },
                callback: function(r) {
                    if (r.message) {
                        frm.set_value('studio_bio', r.message);
                    }
                }
            });
        }
    }
});
