// Basic Bootstrap + jQuery interactivity and form validation

$(function () {
  // Client-side validation for forms with custom rules
  function setupFormValidation(selector, extraValidation) {
    const form = $(selector);
    if (!form.length) return;

    form.on("submit", function (e) {
      let valid = this.checkValidity();

      if (typeof extraValidation === "function") {
        valid = extraValidation(this) && valid;
      }

      if (!valid) {
        e.preventDefault();
        e.stopPropagation();
      }
      $(this).addClass("was-validated");
    });
  }

  // Register form: ensure password match
  setupFormValidation("#registerForm", function (form) {
    const password = $(form).find("#password").val();
    const confirm = $(form).find("#confirm_password").val();
    const confirmInput = $(form).find("#confirm_password");
    if (password !== confirm) {
      confirmInput[0].setCustomValidity("Passwords must match.");
      return false;
    } else {
      confirmInput[0].setCustomValidity("");
      return true;
    }
  });

  // Login, profile, password, contact and admin forms basic validation
  setupFormValidation("#loginForm");
  setupFormValidation("#profileForm");
  setupFormValidation("#passwordForm", function (form) {
    const newPassword = $(form).find("#new_password").val();
    const confirm = $(form).find("#confirm_new_password").val();
    const confirmInput = $(form).find("#confirm_new_password")[0];
    if (newPassword !== confirm) {
      confirmInput.setCustomValidity("Passwords must match.");
      return false;
    } else {
      confirmInput.setCustomValidity("");
      return true;
    }
  });
  setupFormValidation("#contactForm");
  setupFormValidation("#productForm");
  setupFormValidation("#categoryForm");

  // Confirm deletion for dangerous actions
  $(".delete-confirm-btn").on("click", function (e) {
    const ok = confirm("Are you sure you want to delete this item?");
    if (!ok) {
      e.preventDefault();
    }
  });

  // Confirm cart item removal
  $(".cart-remove-btn").on("click", function (e) {
    const ok = confirm("Remove this product from your cart?");
    if (!ok) {
      e.preventDefault();
    }
  });
});

