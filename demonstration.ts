import { FrozenObject } from "./FrozenObject";
type User = {
  id: number;
  name: string;
  meta: {
    roles: string[];
    profile: {
      age: number;
      active: boolean;
    };
  };
  tags: { key: string }[];
};

declare const frozenUser: FrozenObject<User>;

// 1) When variable is FrozenObject<User>, writing any nested property is a compile-time error:
frozenUser.name = "New";               // ❌ Error: cannot assign to 'name' because it is a read-only property
frozenUser.meta.profile.age = 30;     // ❌ Error: cannot assign to 'age' because it is a read-only property
frozenUser.tags[0].key = "x";         // ❌ Error: cannot assign to 'key' because it is a read-only property
frozenUser.meta.roles.push("admin");  // ❌ Error: Property 'push' does not exist on type 'readonly string[]'. (array is readonly)

// 2) But FrozenObject<User> is assignable to User, so code expecting a mutable User accepts it:
function mutateUser(u: User) {
  u.name = "Mutated";
  u.meta.profile.age = 99;
  u.tags[0].key = "mut";
}

// Passing frozenUser to a function that expects a mutable User is allowed (no compile-time error):
mutateUser(frozenUser); // ✅ allowed by TypeScript's structural typing

// Note: inside mutateUser the compiler treats `u` as mutable (because its parameter type is User).
// That is exactly the requirement: existing code that expects a mutable T can still receive a FrozenObject<T>.
