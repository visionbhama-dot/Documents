/* Bhama Vision admin: product gallery and collection image pickers. */
(function ($) {
	'use strict';

	function syncGallery($field) {
		var ids = $field.find('.bv-gallery-list li').map(function () {
			return $(this).data('id');
		}).get();
		$field.find('.bv-gallery-input').val(ids.join(','));
	}

	$(function () {
		var $field = $('.bv-gallery-field');
		if ($field.length) {
			var $list = $field.find('.bv-gallery-list');
			$list.sortable({ update: function () { syncGallery($field); } });

			$field.on('click', '.bv-gallery-remove', function (e) {
				e.preventDefault();
				$(this).closest('li').remove();
				syncGallery($field);
			});

			$field.on('click', '.bv-gallery-add', function (e) {
				e.preventDefault();
				var frame = wp.media({
					title: bvAdmin.galleryTitle,
					button: { text: bvAdmin.button },
					library: { type: 'image' },
					multiple: 'add'
				});
				frame.on('open', function () {
					var selection = frame.state().get('selection');
					$field.find('.bv-gallery-input').val().split(',').forEach(function (id) {
						if (id) {
							var att = wp.media.attachment(id);
							att.fetch();
							selection.add(att);
						}
					});
				});
				frame.on('select', function () {
					$list.empty();
					frame.state().get('selection').each(function (att) {
						var a = att.toJSON();
						var src = a.sizes && a.sizes.thumbnail ? a.sizes.thumbnail.url : a.url;
						$list.append(
							$('<li/>').attr('data-id', a.id).data('id', a.id)
								.append($('<img/>').attr({ src: src, alt: '' }))
								.append('<button type="button" class="bv-gallery-remove" aria-label="Remove">&times;</button>')
						);
					});
					syncGallery($field);
				});
				frame.open();
			});
		}

		// Collection (term) image.
		$(document).on('click', '.bv-term-image__select', function (e) {
			e.preventDefault();
			var $wrap = $(this).closest('.bv-term-image');
			var frame = wp.media({
				title: bvAdmin.imageTitle,
				library: { type: 'image' },
				multiple: false
			});
			frame.on('select', function () {
				var a = frame.state().get('selection').first().toJSON();
				var src = a.sizes && a.sizes.medium ? a.sizes.medium.url : a.url;
				$wrap.find('.bv-term-image__input').val(a.id);
				$wrap.find('.bv-term-image__preview').html($('<img/>').attr({ src: src, alt: '' }));
				$wrap.find('.bv-term-image__remove').prop('hidden', false);
			});
			frame.open();
		});

		$(document).on('click', '.bv-term-image__remove', function (e) {
			e.preventDefault();
			var $wrap = $(this).closest('.bv-term-image');
			$wrap.find('.bv-term-image__input').val('');
			$wrap.find('.bv-term-image__preview').empty();
			$(this).prop('hidden', true);
		});

		// Clear the image after a collection is added via AJAX on the list screen.
		$(document).ajaxComplete(function (event, xhr, settings) {
			if (settings.data && settings.data.indexOf('action=add-tag') !== -1) {
				$('#addtag .bv-term-image__input').val('');
				$('#addtag .bv-term-image__preview').empty();
				$('#addtag .bv-term-image__remove').prop('hidden', true);
			}
		});
	});
})(jQuery);
