export function PageHero({ crumb, title, tag }) {
  return (
    <div className="page-hero">
      <div className="container">
        <div className="crumbs">
          <a href="#home">Home</a> &nbsp;/&nbsp; {crumb}
        </div>
        <h1>{title}</h1>
        <p>{tag}</p>
      </div>
    </div>
  );
}
