
// DeepReadonly utility that handles objects, arrays/tuples, functions and primitive leaves.
// Functions remain as-is (callable) and are not made readonly in their call signature.
type DeepReadonly<T> =
  // leave primitives & functions alone
  T extends Function ? T :
  // arrays / tuples -> ReadonlyArray / readonly tuple
  T extends ReadonlyArray<infer U> ? ReadonlyArray<DeepReadonly<U>> :

  // objects -> recursively readonly properties
  //All properties of T must be deeply readonly: Any attempt to reassign a property at any nesting level should be a compile-time error.
  T extends object ? { readonly [K in keyof T]: DeepReadonly<T[K]> } :
  // primitive fallback
  T;

// The requested name
// The same FrozenObject<T> type must also allow: Reassigning any property of T (even deeply nested) without a compile-time error when used in existing code that expects a mutable T.
export type FrozenObject<T> = DeepReadonly<T>;