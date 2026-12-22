const editButtons = document.querySelectorAll('.edit-btn')
const cancelButtons = document.querySelectorAll('.cancel-btn')

const addAvatarButton = document.querySelector('#addAvatarButton')
const addAvatarInput = document.querySelector('#addAvatarInput')
const cancelImageButton = document.querySelector('#cancelImageButton')
const avatarImg = document.querySelector('#avatarImg')
const usernameInput = document.querySelector('#usernameInput')

editButtons.forEach(button => {
    button.addEventListener("click", function() {
        button.closest(".container-form").classList.add("edit")
        button.closest(".container-form").querySelectorAll(".dissabled-input").forEach(input=>{
            input.disabled = false
        })
    })
})

cancelButtons.forEach(button => {
    button.addEventListener("click", function() {
        button.closest(".container-form").classList.remove("edit")
        button.closest(".container-form").querySelectorAll(".dissabled-input").forEach(input=>{
            input.disabled = true
        })
    })
})


addAvatarButton.addEventListener("click", () => {
    addAvatarInput.click()
})

addAvatarInput.addEventListener("change", ()=>{
    const file = addAvatarInput.files[0]
    if (file){
        avatarImg.src = URL.createObjectURL(file)
    };
})

cancelImageButton.addEventListener('click' , ()=>{
    avatarImg.src = avatarImg.dataset.originalSrc
    usernameInput.value = usernameInput.dataset.originalValue
})

const imageForm = document.querySelector('#imageForm')
const username = document.querySelector("#username")

sendingForm(imageForm , (data)=>{
    console.log(data);
    
    imageForm.classList.remove('edit')
    username.textContent = "@" + usernameInput.value
    avatarImg.dataset.originalSrc = avatarImg.src
    usernameInput.dataset.originalValue = usernameInput.value
})


const passwordForm = document.querySelector('#passwordForm')
const oldPassword = document.querySelector("#oldPassword")
const newPassword1 = document.querySelector("#newPassword1")
const newPassword2 = document.querySelector("#newPassword2")
const cancelPasswordButton = document.querySelector("#cancelPasswordButton")

cancelPasswordButton.addEventListener('click' , ()=>{
    oldPassword.value = ""
    newPassword1.value = ""
    newPassword2.value = ""
})

sendingForm(passwordForm , (data)=>{
    console.log(data);
    
    passwordForm.classList.remove('edit')
    oldPassword.value = ""
    newPassword1.value = ""
    newPassword2.value = ""
})


const mainInfoForm = document.querySelector('#mainInfoForm')
const nameInput = document.querySelector("#nameInput")
const lastNameInput = document.querySelector("#lastNameInput")
const birthDateInput = document.querySelector("#birthDateInput")
const cancelMainInfoButton = document.querySelector("#cancelMainInfoButton")

cancelMainInfoButton.addEventListener('click' , ()=>{
    nameInput.value = nameInput.dataset.valueOriginal
    lastNameInput.value = lastNameInput.dataset.valueOriginal
    birthDateInput.value = birthDateInput.dataset.valueOriginal
})

sendingForm(mainInfoForm , (data)=>{
    console.log(data);
    
    mainInfoForm.classList.remove('edit')
    nameInput.dataset.valueOriginal = nameInput.value
    lastNameInput.dataset.valueOriginal = lastNameInput.value
    birthDateInput.dataset.valueOriginal = birthDateInput.value
    mainInfoForm.querySelectorAll(".dissabled-input").forEach(input=>{
        input.disabled = true
    })
})