import { useForm, type SubmitHandler } from 'react-hook-form'
import { apiFetch } from "../api/clients"
import "../components/button"

type FormData = {
  email: string;
  password: string;
};

function Login() {

  const { register, handleSubmit, formState: { errors } } = useForm<FormData>();

  const onSubmit: SubmitHandler<FormData> = async (data) => {

      let res: Response;
      try {
        res = await apiFetch("/auth/login", {
          method: "POST",
          credentials: "include",
          body: JSON.stringify({
          email: data.email,
          password: data.password
          })
        }, { redirectOnUnauthorized: true });
      }
      catch (error){
        console.error(error)
        return;
      }
      if (!res.ok) {
        console.error("Failed to fetch response");
        return;
      }
      else{
        window.location.href = "/";
      }
    

  }



  return(
        <>
    {/*  From Uiverse.io by rahilansari261  */}
    <form className="background" onSubmit={handleSubmit(onSubmit)}>
        <div className="htmlForm">
        <div className="title">Welcome</div>
        <div className="subtitle">Lets find your account!</div>

        <div className="input-container ic2">

            <input
            {...register("email", {
              required: "email is required",
            })}

            placeholder="" type="email"
            className="input"
            id="email"/>

            {errors.email && <span className="error">{errors.email.message}</span>}

            <div className="cut"></div>
            <label className="iLabel" htmlFor="email">Email</label>
        </div>
        <div className="input-container ic2">


            <input 
            {...register("password", {
              required: "password is required"
            })}
            placeholder=""
            type="password"
            className="input"
            id="password"
            />
            {errors.password && <span className="error">{errors.password.message}</span>}

            <div className="cut cut-short"></div>
            <label className="iLabel" htmlFor="password">Password</label>
        </div>
        <div className="input-container ic2">


        </div>
        <button className="submit" type="submit">submit</button>
        </div>
    </form>
    </>
  )

  
}

export default Login
